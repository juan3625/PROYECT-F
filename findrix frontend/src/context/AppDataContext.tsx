import { createContext, useContext, useEffect, useMemo, useState, type ReactNode } from "react";
import { useAuth } from "./AuthContext";
import { apiFetch } from "../api/client";
import type { Categoria, Gasto, Ingreso, MetaAhorro, Movimiento, Prestamo } from "../types";

interface NuevoGastoInput {
  monto: number;
  descripcion: string;
  categoriaId: string;
  esPagoPendiente: boolean;
  prioridad: Gasto["prioridad"];
  fechaVencimiento?: string;
}

interface NuevoIngresoInput {
  monto: number;
  descripcion: string;
  categoriaId: string;
}

interface NuevaCategoriaInput {
  nombre: string;
  tipo: "gasto" | "ingreso";
  icono: string;
}

interface ActualizarCategoriaInput {
  nombre: string;
  icono: string;
}

interface NuevaMetaInput {
  nombre: string;
  montoMeta: number;
  fechaMeta?: string;
  icono: string;
}

interface NuevoPrestamoInput {
  nombre: string;
  montoTotal: number;
  tipo: Prestamo["tipo"];
  icono: string;
}

interface AppDataContextValue {
  categorias: Categoria[];
  gastos: Gasto[];
  ingresos: Ingreso[];
  gastosDelMes: Gasto[];
  metasAhorro: MetaAhorro[];
  prestamos: Prestamo[];
  movimientos: Movimiento[];
  totalIngresosMes: number;
  totalGastosMes: number;
  balanceMes: number;
  totalAbonosMetasMes: number;
  proximosAVencer: Gasto[];
  cargando: boolean;
  errorCarga: string | null;
  recargarDatos: () => void;
  agregarGasto: (input: NuevoGastoInput) => Promise<void>;
  agregarIngreso: (input: NuevoIngresoInput) => Promise<void>;
  abonarMeta: (metaId: string, monto: number) => Promise<void>;
  abonarPrestamo: (prestamoId: string, monto: number) => Promise<void>;
  marcarGastoPagado: (gastoId: string) => Promise<void>;
  agregarCategoria: (input: NuevaCategoriaInput) => Promise<void>;
  actualizarCategoria: (id: string, input: ActualizarCategoriaInput) => Promise<void>;
  eliminarCategoria: (id: string) => Promise<void>;
  crearMeta: (input: NuevaMetaInput) => Promise<void>;
  actualizarMeta: (id: string, input: NuevaMetaInput) => Promise<void>;
  crearPrestamo: (input: NuevoPrestamoInput) => Promise<void>;
  categoriaPorId: (id: string) => Categoria | undefined;
}

const AppDataContext = createContext<AppDataContextValue | null>(null);

function fechaLocalISO(): string {
  const d = new Date();
  const y = d.getFullYear();
  const m = String(d.getMonth() + 1).padStart(2, "0");
  const dia = String(d.getDate()).padStart(2, "0");
  return `${y}-${m}-${dia}`;
}

function mesActualISO(): string {
  return fechaLocalISO().slice(0, 7);
}

function esDeEsteMes(fechaISO: string): boolean {
  return fechaISO.startsWith(mesActualISO());
}

export function AppDataProvider({ children }: { children: ReactNode }) {
  // AppDataProvider solo se monta dentro de <RequireAuth>, que ya garantiza
  // que hay una sesión activa (y por lo tanto un token) — por eso el "!" es
  // seguro aquí y no en cualquier otro lugar del árbol.
  const { token } = useAuth();

  const [categorias, setCategorias] = useState<Categoria[]>([]);
  const [gastos, setGastos] = useState<Gasto[]>([]);
  const [ingresos, setIngresos] = useState<Ingreso[]>([]);
  const [metasAhorro, setMetasAhorro] = useState<MetaAhorro[]>([]);
  const [prestamos, setPrestamos] = useState<Prestamo[]>([]);
  const [totalAbonosMetasMes, setTotalAbonosMetasMes] = useState(0);
  const [cargando, setCargando] = useState(true);
  const [errorCarga, setErrorCarga] = useState<string | null>(null);
  const [intentoCarga, setIntentoCarga] = useState(0);

  // Carga inicial: las 5 listas en paralelo contra el backend real.
  useEffect(() => {
    if (!token) return;
    let cancelado = false;

    setCargando(true);
    setErrorCarga(null);
    Promise.all([
      apiFetch<Categoria[]>("/categorias", {}, token),
      apiFetch<Gasto[]>("/gastos", {}, token),
      apiFetch<Ingreso[]>("/ingresos", {}, token),
      apiFetch<MetaAhorro[]>("/metas-ahorro", {}, token),
      apiFetch<Prestamo[]>("/prestamos", {}, token),
      apiFetch<{ total: number }>("/metas-ahorro/abonos-mes", {}, token),
    ])
      .then(([cat, gas, ing, metas, prest, abonos]) => {
        if (cancelado) return;
        setCategorias(cat);
        setGastos(gas);
        setIngresos(ing);
        setMetasAhorro(metas);
        setPrestamos(prest);
        setTotalAbonosMetasMes(abonos.total);
      })
      .catch((err) => {
        console.error("No se pudieron cargar los datos de Findrix:", err);
        setErrorCarga(err instanceof Error ? err.message : "No se pudieron cargar tus datos.");
      })
      .finally(() => {
        if (!cancelado) setCargando(false);
      });

    return () => {
      cancelado = true;
    };
  }, [token, intentoCarga]);

  const categoriaPorId = (catId: string) => categorias.find((c) => c.id === catId);

  const agregarGasto = async (input: NuevoGastoInput) => {
    const nuevo = await apiFetch<Gasto>(
      "/gastos",
      { method: "POST", body: JSON.stringify({ ...input, fecha: fechaLocalISO() }) },
      token
    );
    setGastos((prev) => [nuevo, ...prev]);
  };

  const agregarIngreso = async (input: NuevoIngresoInput) => {
    const nuevo = await apiFetch<Ingreso>(
      "/ingresos",
      { method: "POST", body: JSON.stringify({ ...input, fecha: fechaLocalISO() }) },
      token
    );
    setIngresos((prev) => [nuevo, ...prev]);
  };

  const abonarMeta = async (metaId: string, monto: number) => {
    const metaAnterior = metasAhorro.find((meta) => meta.id === metaId);
    const actualizada = await apiFetch<MetaAhorro>(
      `/metas-ahorro/${metaId}/abonos`,
      { method: "POST", body: JSON.stringify({ monto }) },
      token
    );
    setMetasAhorro((prev) => prev.map((m) => (m.id === metaId ? actualizada : m)));
    if (metaAnterior) {
      const aplicado = Math.max(0, actualizada.montoActual - metaAnterior.montoActual);
      setTotalAbonosMetasMes((prev) => prev + aplicado);
    }
  };

  const abonarPrestamo = async (prestamoId: string, monto: number) => {
    const actualizado = await apiFetch<Prestamo>(
      `/prestamos/${prestamoId}/abonos`,
      { method: "POST", body: JSON.stringify({ monto }) },
      token
    );
    setPrestamos((prev) => prev.map((p) => (p.id === prestamoId ? actualizado : p)));
  };

  const marcarGastoPagado = async (gastoId: string) => {
    const actualizado = await apiFetch<Gasto>(
      `/gastos/${gastoId}/marcar-pagado`,
      { method: "PATCH" },
      token
    );
    setGastos((prev) => prev.map((g) => (g.id === gastoId ? actualizado : g)));
  };

  const agregarCategoria = async (input: NuevaCategoriaInput) => {
    const nueva = await apiFetch<Categoria>(
      "/categorias",
      { method: "POST", body: JSON.stringify(input) },
      token
    );
    setCategorias((prev) => [...prev, nueva]);
  };

  const actualizarCategoria = async (id: string, input: ActualizarCategoriaInput) => {
    const actualizada = await apiFetch<Categoria>(`/categorias/${id}`, {
      method: "PUT", body: JSON.stringify(input),
    }, token);
    setCategorias((prev) => prev.map((categoria) => categoria.id === id ? actualizada : categoria));
  };

  const eliminarCategoria = async (id: string) => {
    await apiFetch<void>(`/categorias/${id}`, { method: "DELETE" }, token);
    setCategorias((prev) => prev.filter((categoria) => categoria.id !== id));
  };

  const crearMeta = async (input: NuevaMetaInput) => {
    const nueva = await apiFetch<MetaAhorro>(
      "/metas-ahorro",
      { method: "POST", body: JSON.stringify(input) },
      token
    );
    setMetasAhorro((prev) => [...prev, nueva]);
  };

  const actualizarMeta = async (id: string, input: NuevaMetaInput) => {
    const actualizada = await apiFetch<MetaAhorro>(
      `/metas-ahorro/${id}`,
      { method: "PUT", body: JSON.stringify(input) },
      token
    );
    setMetasAhorro((prev) => prev.map((meta) => (meta.id === id ? actualizada : meta)));
  };

  const crearPrestamo = async (input: NuevoPrestamoInput) => {
    const nuevo = await apiFetch<Prestamo>(
      "/prestamos",
      { method: "POST", body: JSON.stringify(input) },
      token
    );
    setPrestamos((prev) => [...prev, nuevo]);
  };

  const movimientos: Movimiento[] = useMemo(() => {
    const g: Movimiento[] = gastos.map((x) => ({ tipo: "gasto", ...x }));
    const i: Movimiento[] = ingresos.map((x) => ({ tipo: "ingreso", ...x }));
    return [...g, ...i].sort((a, b) => (a.fecha < b.fecha ? 1 : -1));
  }, [gastos, ingresos]);

  const gastosDelMes = useMemo(() => gastos.filter((g) => esDeEsteMes(g.fecha)), [gastos]);
  const ingresosDelMes = useMemo(() => ingresos.filter((i) => esDeEsteMes(i.fecha)), [ingresos]);
  const totalGastosMes = useMemo(
    () => gastosDelMes.reduce((sum, g) => sum + g.monto, 0),
    [gastosDelMes]
  );
  const totalIngresosMes = useMemo(
    () => ingresosDelMes.reduce((sum, i) => sum + i.monto, 0),
    [ingresosDelMes]
  );
  const balanceMes = totalIngresosMes - totalGastosMes - totalAbonosMetasMes;

  const proximosAVencer = useMemo(
    () =>
      gastos
        .filter((g) => g.estado === "pendiente" && g.fechaVencimiento)
        .sort((a, b) => (a.fechaVencimiento! < b.fechaVencimiento! ? -1 : 1)),
    [gastos]
  );

  const value: AppDataContextValue = {
    categorias,
    gastos,
    ingresos,
    gastosDelMes,
    metasAhorro,
    prestamos,
    movimientos,
    totalIngresosMes,
    totalGastosMes,
    balanceMes,
    totalAbonosMetasMes,
    proximosAVencer,
    cargando,
    errorCarga,
    recargarDatos: () => setIntentoCarga((valor) => valor + 1),
    agregarGasto,
    agregarIngreso,
    abonarMeta,
    abonarPrestamo,
    marcarGastoPagado,
    agregarCategoria,
    actualizarCategoria,
    eliminarCategoria,
    crearMeta,
    actualizarMeta,
    crearPrestamo,
    categoriaPorId,
  };

  return <AppDataContext.Provider value={value}>{children}</AppDataContext.Provider>;
}

export function useAppData() {
  const ctx = useContext(AppDataContext);
  if (!ctx) throw new Error("useAppData debe usarse dentro de <AppDataProvider>");
  return ctx;
}

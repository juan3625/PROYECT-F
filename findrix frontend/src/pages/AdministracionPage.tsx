import { useEffect, useState } from "react";
import { Navigate } from "react-router-dom";
import { ShieldCheck, UserCheck, UserX } from "lucide-react";
import { useAuth } from "../context/AuthContext";
import { apiFetch } from "../api/client";
import { FeedbackMessage } from "../components/ui/FeedbackMessage";
import { EmptyState } from "../components/ui/EmptyState";

type CuentaAdmin = {
  id: string;
  nombre: string;
  correo: string;
  tieneGoogle: boolean;
  correoVerificado: boolean;
  rol: "usuario" | "administrador";
  activo: boolean;
  creadoEn: string;
};

export function AdministracionPage() {
  const { usuario, token } = useAuth();
  const [cuentas, setCuentas] = useState<CuentaAdmin[]>([]);
  const [cargando, setCargando] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [procesando, setProcesando] = useState<string | null>(null);

  useEffect(() => {
    if (usuario?.rol !== "administrador") return;
    apiFetch<CuentaAdmin[]>("/admin/usuarios", {}, token)
      .then(setCuentas)
      .catch((err) => setError(err instanceof Error ? err.message : "No se pudieron cargar las cuentas."))
      .finally(() => setCargando(false));
  }, [token, usuario?.rol]);

  if (usuario?.rol !== "administrador") {
    return <Navigate to="/mas" replace />;
  }

  const cambiarEstado = async (cuenta: CuentaAdmin) => {
    const accion = cuenta.activo ? "desactivar" : "activar";
    if (!window.confirm(`¿Confirmas ${accion} la cuenta de ${cuenta.nombre}?`)) return;
    setProcesando(cuenta.id);
    setError(null);
    try {
      const actualizada = await apiFetch<CuentaAdmin>(
        `/admin/usuarios/${cuenta.id}/activo`,
        { method: "PATCH", body: JSON.stringify({ activo: !cuenta.activo }) },
        token
      );
      setCuentas((prev) => prev.map((item) => (item.id === cuenta.id ? actualizada : item)));
    } catch (err) {
      setError(err instanceof Error ? err.message : "No se pudo cambiar el estado de la cuenta.");
    } finally {
      setProcesando(null);
    }
  };

  return (
    <div className="mx-auto flex w-full max-w-5xl flex-col gap-5 px-5 pt-6 sm:px-8 lg:px-10">
      <div className="flex items-center gap-3">
        <ShieldCheck className="text-primary" size={24} />
        <div>
          <p className="font-display text-xl text-primary-dark">Administración</p>
          <p className="text-sm text-neutral">Panel exclusivo para administradores de Findrix.</p>
        </div>
      </div>
      {error && <FeedbackMessage tipo="error">{error}</FeedbackMessage>}
      {cargando ? <p className="text-sm text-neutral">Cargando cuentas…</p> : cuentas.length === 0 ? <EmptyState titulo="No hay cuentas registradas" descripcion="Cuando existan cuentas aparecerán aquí." /> : (
        <div className="overflow-hidden rounded-2xl border border-secondary/40 bg-surface">
          {cuentas.map((cuenta) => (
            <div key={cuenta.id} className="flex flex-col gap-3 border-b border-secondary/20 p-4 last:border-b-0 sm:flex-row sm:items-center sm:justify-between">
              <div>
                <p className="font-semibold text-primary-dark">{cuenta.nombre}</p>
                <p className="text-sm text-neutral">{cuenta.correo}</p>
                <p className="mt-1 text-xs text-neutral">Rol: {cuenta.rol} · {cuenta.tieneGoogle ? "Google vinculado" : "Cuenta local"} · {cuenta.correoVerificado ? "Correo verificado" : "Correo no verificado"}</p>
              </div>
              <button onClick={() => cambiarEstado(cuenta)} disabled={procesando === cuenta.id || cuenta.id === usuario.id} className={`inline-flex items-center justify-center gap-2 rounded-xl px-3 py-2 text-sm font-semibold disabled:cursor-not-allowed disabled:opacity-50 ${cuenta.activo ? "border border-danger/40 text-danger" : "bg-primary text-surface"}`}>
                {cuenta.activo ? <UserX size={16} /> : <UserCheck size={16} />}
                {procesando === cuenta.id ? "Guardando…" : cuenta.activo ? "Desactivar" : "Activar"}
              </button>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

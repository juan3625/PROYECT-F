import { useState } from "react";
import type { MetaAhorro } from "../../types";
import { useAppData } from "../../context/AppDataContext";
import { FeedbackMessage } from "../ui/FeedbackMessage";
import { Icon, iconosCategoria } from "../ui/Icon";

export function EditarMetaForm({ meta, onListo }: { meta: MetaAhorro; onListo: () => void }) {
  const { actualizarMeta } = useAppData();
  const [nombre, setNombre] = useState(meta.nombre);
  const [monto, setMonto] = useState(String(meta.montoMeta));
  const [fechaMeta, setFechaMeta] = useState(meta.fechaMeta ?? "");
  const [icono, setIcono] = useState(meta.icono);
  const [guardando, setGuardando] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [exito, setExito] = useState<string | null>(null);

  const guardar = async () => {
    if (!nombre.trim() || Number(monto) <= 0) {
      setError("Escribe un nombre y un monto mayor que cero.");
      return;
    }
    setGuardando(true);
    setError(null);
    try {
      await actualizarMeta(meta.id, {
        nombre: nombre.trim(),
        montoMeta: Number(monto),
        fechaMeta: fechaMeta || undefined,
        icono,
      });
      setExito("La meta se actualizó correctamente.");
      window.setTimeout(onListo, 450);
    } catch (err) {
      setError(err instanceof Error ? err.message : "No se pudo actualizar la meta.");
    } finally {
      setGuardando(false);
    }
  };

  return (
    <div className="flex flex-col gap-5">
      <div>
        <p className="font-display text-lg text-primary-dark">Editar meta</p>
        <p className="text-xs text-neutral">Esta acción está disponible para administradores.</p>
      </div>
      <input value={nombre} onChange={(e) => setNombre(e.target.value)} className="rounded-xl border border-secondary/50 bg-base-soft px-4 py-2.5 text-sm text-primary-dark outline-none focus:border-primary" aria-label="Nombre de la meta" />
      <label className="flex flex-col gap-1">
        <span className="text-xs font-medium text-neutral">Monto objetivo</span>
        <input inputMode="numeric" value={monto} onChange={(e) => setMonto(e.target.value.replace(/\D/g, ""))} className="rounded-xl border border-secondary/50 bg-base-soft px-4 py-2.5 text-sm text-primary-dark outline-none focus:border-primary" />
      </label>
      <label className="flex flex-col gap-1">
        <span className="text-xs font-medium text-neutral">Fecha meta (opcional)</span>
        <input type="date" value={fechaMeta} onChange={(e) => setFechaMeta(e.target.value)} className="rounded-xl border border-secondary/50 bg-base-soft px-4 py-2.5 text-sm text-primary-dark outline-none focus:border-primary" />
      </label>
      <div>
        <p className="mb-2 text-sm font-semibold text-primary-dark">Ícono</p>
        <div className="grid grid-cols-6 gap-2">
          {iconosCategoria.map((nombreIcono) => (
            <button key={nombreIcono} type="button" onClick={() => setIcono(nombreIcono)} aria-label={`Elegir ${nombreIcono}`} className={`flex h-10 w-10 items-center justify-center rounded-xl border ${icono === nombreIcono ? "border-primary bg-primary/10 text-primary" : "border-secondary/50 text-neutral"}`}>
              <Icon nombre={nombreIcono} size={18} />
            </button>
          ))}
        </div>
      </div>
      {error && <FeedbackMessage tipo="error">{error}</FeedbackMessage>}
      {exito && <FeedbackMessage tipo="exito">{exito}</FeedbackMessage>}
      <button onClick={guardar} disabled={guardando} className="rounded-xl bg-primary py-3 text-sm font-semibold text-surface disabled:opacity-40">
        {guardando ? "Guardando…" : "Guardar cambios"}
      </button>
    </div>
  );
}

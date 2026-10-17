import { useRegisterSW } from "virtual:pwa-register/react";

export function PwaReloadPrompt() {
  const {
    needRefresh: [needRefresh, setNeedRefresh],
    updateServiceWorker,
  } = useRegisterSW();

  if (!needRefresh) {
    return null;
  }

  return (
    <div
      role="alert"
      aria-live="assertive"
      className="fixed bottom-4 right-4 z-50 flex flex-col gap-3 rounded-lg border border-gray-200 bg-white p-4 shadow-lg sm:flex-row sm:items-center sm:gap-4"
    >
      <div className="flex flex-col">
        <span className="text-sm font-semibold text-gray-900">
          Nueva versión disponible
        </span>
        <span className="text-xs text-gray-600">
          Hay una actualización lista para aplicarse.
        </span>
      </div>
      <div className="flex items-center gap-2">
        <button
          type="button"
          onClick={() => updateServiceWorker(true)}
          className="rounded-md bg-blue-600 px-3 py-1.5 text-xs font-medium text-white transition-colors hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2"
        >
          Recargar
        </button>
        <button
          type="button"
          onClick={() => setNeedRefresh(false)}
          className="rounded-md border border-gray-300 bg-white px-3 py-1.5 text-xs font-medium text-gray-700 transition-colors hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-gray-400 focus:ring-offset-2"
        >
          Cerrar
        </button>
      </div>
    </div>
  );
}

export default PwaReloadPrompt;

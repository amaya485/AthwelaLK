// Backend address. Override with window.ATHWELA_API in index.html.
declare global {
  interface Window {
    ATHWELA_API?: string;
  }
}

export const API_BASE: string =
  (typeof window !== 'undefined' && window.ATHWELA_API) || 'http://127.0.0.1:8000/api/v1';

// Backend path -> full address
export function absoluteUrl(path: string | null | undefined): string | null {
  if (!path) return null;
  if (/^https?:/i.test(path)) return path;
  const origin = API_BASE.replace(/\/api\/v1\/?$/, '');
  return origin + path;
}

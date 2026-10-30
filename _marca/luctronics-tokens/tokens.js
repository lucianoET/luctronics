// GERADO por gen_tokens.py — tokens para uso em JS/Svelte (gráficos, canvas, HA)
export const TEMAS = {
  "escuro": {
    "bg": "#0A0F1E",
    "surface": "#121A33",
    "surface-2": "#1A2240",
    "border": "#2A3458",
    "text": "#F4F6FB",
    "text-2": "#C5CCE0",
    "text-3": "#8A95B0",
    "brand": "#7EB5FF",
    "brand-hover": "#A9CDFF",
    "on-brand": "#0A0F1E",
    "focus": "#7EB5FF",
    "ok": "#00C48C",
    "warn": "#F5A524",
    "crit": "#FF6B5E",
    "info": "#7EB5FF",
    "off": "#8A95B0",
    "on-accent": "#0A0F1E"
  },
  "claro": {
    "bg": "#F4F6FB",
    "surface": "#FFFFFF",
    "surface-2": "#EEF3FF",
    "border": "#DDE3F0",
    "text": "#0A0F1E",
    "text-2": "#4A5578",
    "text-3": "#5B6478",
    "brand": "#0057FF",
    "brand-hover": "#0046CC",
    "on-brand": "#FFFFFF",
    "focus": "#0057FF",
    "ok": "#00805C",
    "warn": "#9A5B00",
    "crit": "#C8231B",
    "info": "#0046CC",
    "off": "#5B6478",
    "on-accent": "#FFFFFF"
  }
}
export const GRUPOS = {
  "core": {
    "nome": "Core",
    "claro": "#1A2240",
    "escuro": "#AAB6D8",
    "tile": "#1A2240",
    "tile-escuro": "#33407A"
  },
  "manutencao": {
    "nome": "Manutenção (CMMS)",
    "claro": "#C2410C",
    "escuro": "#FB923C",
    "tile": "#C2410C",
    "tile-escuro": "#C2410C"
  },
  "calibracao": {
    "nome": "Calibração",
    "claro": "#6D28D9",
    "escuro": "#A78BFA",
    "tile": "#6D28D9",
    "tile-escuro": "#6D28D9"
  },
  "bms": {
    "nome": "BMS",
    "claro": "#0E7490",
    "escuro": "#2BC4DC",
    "tile": "#0E7490",
    "tile-escuro": "#0E7490"
  },
  "seguranca": {
    "nome": "Segurança",
    "claro": "#9F1239",
    "escuro": "#FB7185",
    "tile": "#9F1239",
    "tile-escuro": "#9F1239"
  },
  "iot": {
    "nome": "Produtos IoT",
    "claro": "#0057FF",
    "escuro": "#7EB5FF",
    "tile": "#0057FF",
    "tile-escuro": "#0057FF"
  }
}
export const corGrupo = (g, tema = 'escuro') => (GRUPOS[g] || GRUPOS.iot)[tema]
export const tileGrupo = (g, tema = 'escuro') => (GRUPOS[g] || GRUPOS.iot)[tema === 'escuro' ? 'tile-escuro' : 'tile']

// Aman Ambil Nilai — implementasi JavaScript

export function hash_get(...args) {
  const [d, key, defv] = args;
  return Object.prototype.hasOwnProperty.call(d, key) ? d[key] : defv;
}

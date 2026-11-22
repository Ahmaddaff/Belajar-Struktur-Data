// Valid Palindrome — implementasi JavaScript

export function is_palindrome(...args) {
  const [s] = args;
  const t = s.toLowerCase().replace(/[^a-z0-9]/g, '');
  return t === t.split('').reverse().join('');
}

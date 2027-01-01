/** "{n} artículo encontrado|{n} artículos encontrados" -> la forma que toca. */
export function countText(text: string, n: number) {
  const [one, many = one] = text.split("|");
  return (n === 1 ? one : many).replace("{n}", String(n));
}

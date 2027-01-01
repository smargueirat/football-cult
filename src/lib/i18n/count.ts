/** "{n} artículo encontrado|{n} artículos encontrados" -> la forma que toca. */
export const countText = (text: string, n: number) => text.split("|")[n === 1 ? 0 : 1].replace("{n}", String(n));

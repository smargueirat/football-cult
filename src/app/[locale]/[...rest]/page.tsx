import { notFound } from "next/navigation";

// Cualquier dirección que no existe dentro de un idioma: sin esta ruta Next
// respondía su 404 en blanco, en inglés y sin menú, en vez de not-found.tsx.
export default function Unknown(): never {
  notFound();
}

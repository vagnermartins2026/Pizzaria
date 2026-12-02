// Nome novo (dono, 01/12/2026): Pede Pizza, slogan "Pediu, pagou, tá no forno", domínio pedepizzaapp.com.br.
// Falha antes, passa depois: no código antigo o nome era "Pizzalia" e os endereços eram pizzalia.com.br / pizzalia.app.
import { describe, it, expect } from "vitest";
import { readFileSync, readdirSync, statSync } from "node:fs";
import { join } from "node:path";
import { MARCA } from "../config/marca";

const raiz = join(__dirname, "..", "..");
function arquivos(dir: string): string[] {
  return readdirSync(dir).flatMap((n) => {
    const c = join(dir, n);
    if (n === "node_modules" || n === "dist" || n === "dist-ssr") return [];
    return statSync(c).isDirectory() ? arquivos(c) : [c];
  });
}

describe("Pede Pizza · nome, slogan e endereços do site de vendas", () => {
  it("marca, slogan e endereços novos", () => {
    expect(MARCA.nome).toBe("Pede Pizza");
    expect(MARCA.slogan).toBe("Pediu, pagou, tá no forno");
    expect(MARCA.dominio).toBe("pedepizzaapp.com.br");
    expect(MARCA.app).toBe("https://app.pedepizzaapp.com.br");
    expect(MARCA.linkDePedidos.startsWith("app.pedepizzaapp.com.br")).toBe(true);
  });

  it("o slogan aparece no rodapé", () => {
    expect(readFileSync(join(raiz, "src/components/Base.tsx"), "utf8")).toMatch(/\{MARCA\.slogan\}/);
  });

  it("o nome antigo não aparece em nenhum texto público (páginas, html, arquivos públicos)", () => {
    const publicos = [join(raiz, "index.html"), ...arquivos(join(raiz, "public")).filter((f) => !/\.png$/.test(f)),
      ...arquivos(join(raiz, "src")).filter((f) => !f.includes(`${"teste"}`) && !f.endsWith("marca.ts"))];
    for (const f of publicos) expect(readFileSync(f, "utf8"), f).not.toMatch(/pizzalia/i);
  });

  it("nenhum artigo feminino antes do nome (\"a Pede Pizza\" soaria errado)", () => {
    for (const f of arquivos(join(raiz, "src")).filter((x) => /\.(ts|tsx)$/.test(x))) {
      expect(readFileSync(f, "utf8"), f).not.toMatch(/\b(A|a|da|na|pela)\s+\$?\{MARCA\.nome\}/);
    }
  });
});

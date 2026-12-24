# osu! Skin Studio
Editor local de skins do osu!, com foco em mania. Versão 0.1.0, de desenvolvimento.

## Rodar e compilar
Requer Node 22, Rust estável e os [pré-requisitos do Tauri](https://tauri.app/start/prerequisites/).

    npm install
    npm run dev      # janela de desenvolvimento
    npm run build    # instaladores em src-tauri/target/release/bundle
    npm test         # requer: pip install playwright && playwright install chromium

## Estrutura
- `app/index.html`: interface e lógica (um arquivo, JavaScript puro, JSZip embutido)
- `src-tauri/`: janela nativa, salvar arquivo e abrir por duplo clique
- `tests/`: teste de fumaça no navegador

## Limitações conhecidas
Builds desktop ainda não verificados. No macOS, confirmações do navegador e abrir por duplo clique podem não funcionar. Sem atualização automática, assinatura ou modo portátil.

## Contribuir
Abra uma issue descrevendo o problema ou a ideia; rode `npm test` antes do pull request.

## Terceiros
JSZip (MIT ou GPLv3; usado sob MIT), Tauri (MIT/Apache-2.0), rfd (MIT).

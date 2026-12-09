# ArchivIA V2 — Motor nativo e desempenho

Estado em 09/12/2026 — PR #15, base develop/v2.0.0. Código integrado na branch de trabalho e homologado localmente pelo usuário em 09/12/2026; consolidação na base pelo PR #15.

## Arquitetura e contratos

Python/NumPy mantém a referência matemática e o diagnóstico. O módulo opcional _archivia_native (C++17, pybind11) não exige GPU. native_bridge.py seleciona capacidades independentemente: wave (api_version=1), extract_profiles (profiles_api_version=2, pairwise), coefficient_nodes (coefficient_nodes_api_version=1) e wave_batch (wave_batch_api_version=1). A medição vetorizada permanece em NumPy. Os filtros residual e periódico completo/complementar selecionam backend auto, numpy ou native; binários anteriores usam os kernels disponíveis e os fallbacks existentes. O Wave Batch acumula os harmônicos ativos em ordem original por canal e tile, reutiliza a interpolação horizontal, libera o GIL e não introduz threads internas. Não altera parâmetros, máscaras, transparência, critérios de aceitação ou geometria. Não alterar inputs durante execução nativa.

## Compilação Windows (ambiente homologado anteriormente)

Python 3.12 x64, MSVC 2019 x64, CMake e pybind11 no ambiente virtual. Na raiz, Git Bash:

```bash
cmake -S native -B native/build -G "Visual Studio 16 2019" -A x64 -DPython_EXECUTABLE="$(python -c 'import sys; print(sys.executable)')" -Dpybind11_DIR="$(python -m pybind11 --cmakedir)"
cmake --build native/build --config Release
cmake --install native/build --config Release --prefix "$(pwd -W)/src"
python -c "from archivia import native_bridge as n; print(n.native_available(), n.pairwise_profiles_available(), n.coefficient_nodes_available(), n.wave_batch_available())"
python -m unittest discover -s tests -p "test_native*.py" -v
python -m unittest discover -s tests -v
```

Recompilar quando o C++ ou ABI mudar. Sem módulo compilado, o backend automático usa NumPy; testes nativos podem ser ignorados, portanto verificar as quatro capacidades antes da homologação.

## Medições locais fornecidas pelo usuário

Fotografia privada RGBA, 760 x 1292, período 23,45 px, cinco execuções sem instrumentação. Não publicar fotografia, caminhos pessoais ou pesos.

| Método | NumPy (s) | C++ anterior (s) | Wave Batch (s, comparação direta) | Aceleração |
|---|---:|---:|---:|---:|
| Residual | 2,4398 | 1,5107 | 1,4507 | 1,04x |
| Perfil completo | 1,4762 | 0,7775 | 0,6498 | 1,20x |
| Complementar | — | — | — | rejeitado pela medição nos três caminhos |

Os tempos NumPy pertencem a uma rodada separada da comparação C++ anterior/lote (novo C++ nessa rodada: 1,4446 e 0,6550 s). Pixels e relatórios iguais, delta máximo zero, nos três métodos. Benchmark isolado Wave Batch: 15/15 cenários exatos contra C++ anterior, 1,53–2,96x; coeficientes: 9/9 exatos, 87,13–390,01x.

Profiler de perfil completo: NumPy 1,9462 s; motor nativo 0,8319 s, parity=True. Histórico perfilado: 2,0760 → 1,7165 → 1,2058 → 1,0774 → 0,9666 → 0,8319 s (59,93% de redução histórica, não comparação simultânea). Interpolação: 3498 → 318 chamadas; tempo próprio 157,166 → 62,494 ms. Tempos de profiler não equivalem à latência da GUI.

Reprodução local (substituir caminho pela própria cópia de teste):

```bash
python scripts/benchmark_native_wave_batch.py
python scripts/benchmark_native_restoration.py --image "/caminho/foto.png" --period 23.45 --runs 5 --compare-wave-batch
python scripts/profile_native_restoration.py --image "/caminho/foto.png" --period 23.45 --modeled-orders 1 2 --method profile_full --top 20
```

## Qualidade e próxima investigação

Prévia manual: 63/64 regiões, 862290 pixels alterados, teto 8 níveis RGB, 8714 pixels limitados. RMS periódico completo de luminosidade 2,75 → 0,45; R-G 2,80 → 0,58; B-G 1,42 → 0,46. Permanecem faixas visíveis, especialmente no cabelo; não há evidência de aumento de qualidade frente ao motor anterior. Igualdade de saída é objetivo desta otimização, não prova de restauração perfeita. Próxima rodada: diagnóstico somente leitura de modelos aditivo, multiplicativo e híbrido, com validação sintética, regiões de brilho distintas e avaliação de detalhes preservados. Não presumir mecanismo de dano nem modificar filtros antes de validar evidência.

## Integração e rastreabilidade

PR #14 consolidou a cadeia anterior na develop/v2.0.0. PR #15 concentra Wave Batch; merge convencional com aprovação da suíte local informada pelo usuário. main e release/v1.0.0 preservadas. PRs históricos divergentes #1, #3, #4, #5 e #10 não fazem parte desta entrega. Mapas gerados em docs/code-map/; conferir SOURCE_COMMIT.txt e execução do workflow, não editar manualmente os mapas.

## Aceite final (09/12/2026)

Usuário confirmou que todos os testes passaram após a integração e atualização documental. Contagem e skips não informados; não se atribui uma execução independente ao assistente. Benchmarks e avaliação visual anteriores permanecem a evidência de paridade e desempenho. Nenhuma mudança de código executável nesta atualização documental.

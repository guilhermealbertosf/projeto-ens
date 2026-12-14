# 📚 Ecossistema Nacional do Saber (ENS+)

**Conectando pessoas ao conhecimento por meio da tecnologia e da educação.**

## 🧭 Duas versões neste repositório

| Versão | Pasta | O que é |
|---|---|---|
| **Demonstração** | [`docs/`](docs/) | Front-end original em HTML, CSS e JavaScript, com correções. Não coleta dados. [Ver online](https://guilhermealbertosf.github.io/projeto-ens/) |
| **Completa (v2)** | [`app/`](app/) | Aplicação Flask com contas, banco de dados e progresso por lição. Roda localmente. |

## 📌 Sobre o projeto
O ENS+ é uma iniciativa educacional que propõe ampliar o acesso à educação por meio da tecnologia. Prevê uma infraestrutura nacional de internet pública e gratuita para fins educacionais, priorizando regiões rurais, comunidades quilombolas, indígenas e periferias urbanas, além de chips com dados móveis para estudantes e professores, em parceria com operadoras.

## 🎯 Objetivos
- Democratizar o acesso à educação.
- Ampliar a aprendizagem em regiões com pouca conectividade.
- Oferecer conteúdos em diferentes níveis de ensino.
- Incentivar competências digitais e profissionais.
- Tornar o aprendizado mais interativo e personalizado.

## 💡 Proposta educacional
| Nível | Descrição |
|---|---|
| 🟢 Básico | Alfabetização digital, letramento e fundamentos. |
| 🟡 Intermediário | Aprofundamento curricular, cidadania digital e competências profissionais. |
| 🔵 Avançado | Tecnologia, ciência de dados, robótica e mercado de trabalho. |

**Cursos:** Português, Matemática, Inglês, Química, Física, História, Filosofia e Artes. Por enquanto, só Português tem conteúdo.

**Recursos planejados (ainda não implementados):** videoaulas interativas, jogos educativos, realidade aumentada, trilhas personalizadas, biblioteca digital e a assistente ENS+IA.

**Iniciativas relacionadas:** Book Station e Biblioteca do Estudante.

## ✨ Novidades da v2
- Cadastro, login, logout e exclusão de conta.
- Senhas com hash e proteção CSRF.
- Progresso salvo por lição.
- Layout responsivo e tema escuro.
- Testes com pytest e GitHub Actions.

**Tecnologias:** HTML, CSS, JavaScript (demonstração); Python, Flask, SQLAlchemy, SQLite e Jinja (v2).

## ▶️ Como executar no Linux (Ubuntu)

**1. Pré-requisitos**
```bash
sudo apt update
sudo apt install git python3 python3-venv python3-pip
```
**2. Baixe o projeto**
```bash
git clone https://github.com/guilhermealbertosf/projeto-ens.git
cd projeto-ens
```
**3. Versão de demonstração:** abra o arquivo no navegador.
```bash
xdg-open docs/index.html
```
**4. Versão completa**
```bash
cd app
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m flask --app app run --debug
```
Acesse http://127.0.0.1:5000. Para parar, use `Ctrl+C`.

**5. Testes** (dentro de `app/`)
```bash
.venv/bin/python -m pytest
```

## 🎓 Formação e desenvolvimento
O ENS+ foi desenvolvido durante a formação **Programação Full-Stack**, da **Cesar School em parceria com a Embraer**, em Recife (PE). No projeto original, atuei no front-end e no back-end e participei do pitch de 5 minutos. A v2 é uma evolução posterior, feita aplicando conhecimentos de IA Prompting, que conecta interface e banco de dados. O passo-a-passo e o código descritos anteriormente passaram por testes e revisões e estão funcionando adequadamente.

## 👥 Autores
Brenda Zilma, David Adriel, Guilherme Alberto(Eu) e Israel Domingos. Veja a [licença](LICENSE.md).

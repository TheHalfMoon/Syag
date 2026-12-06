# Syag — त्वरित शुरुआत

Syag स्थानीय स्रोत कोड और दस्तावेज़ों को डेवलपर और कोडिंग सहायकों के लिए खोज योग्य ज्ञान ग्राफ़ में बदलता है।

## इंस्टॉलेशन

Git और uv इंस्टॉल करें। पैकेज अभी PyPI पर प्रकाशित नहीं है; आधिकारिक स्रोत का उपयोग करें।

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## स्थानीय विश्लेषण

प्रोजेक्ट फ़ोल्डर में backend को none सेट करें। कोड विश्लेषण के लिए मॉडल या सशुल्क API आवश्यक नहीं है।

Bash / Zsh:

~~~sh
export SYAG_BACKEND=none
syag extract . --code-only --max-workers 1
syag cluster-only . --no-label
~~~

Windows PowerShell:

~~~powershell
$env:SYAG_BACKEND = 'none'
syag extract . --code-only --max-workers 1
syag cluster-only . --no-label
~~~

syag-out/graph.html

~~~sh
syag tree
syag export callflow-html
~~~

## खोज और एकीकरण

फ़ंक्शन के नाम अपने प्रोजेक्ट के अनुसार बदलें और केवल आवश्यक एकीकरण चुनें। परिणामों की जाँच करें।

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## अधिक जानकारी

दस्तावेज़ों के लिए स्थानीय Ollama कॉन्फ़िगर किया जा सकता है। पूर्ण गाइड MCP, निर्यात, अपडेट और गोपनीयता समझाती है। वेबसाइट और होस्टेड सेवा अभी शामिल नहीं हैं।

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## यह क्या करता है

आपको बॉक्स से बाहर क्या मिलता है:

| क्षमता | आपको क्या मिलता है |
|---|---|
| **सबसे अधिक जुड़े कंपोनेंट्स** | वे अवधारणाएं जिनसे होकर सब कुछ प्रवाहित होता है — ग्राफ के हब (जिन्हें *god nodes* भी कहा जाता है) |
| **सबसिस्टम** | ग्राफ को संगठित समूहों में विभाजित किया गया (Leiden *समुदाय*), प्रत्येक पर एक LLM-मुक्त लेबल के साथ |
| **Cross-file links** | `calls` / `imports` / `inherits` / `mixes_in` जो tree-sitter AST के ज़रिए ~40 भाषाओं में सुलझाए जाते हैं |
| **Query, path, explain** | कोई सवाल पूछें, दो चीज़ों के बीच का रास्ता ट्रेस करें, या किसी एक अवधारणा की व्याख्या कराएं, सब कुछ `graph.json` के विरुद्ध |
| **Rationale + doc refs** | `# NOTE:` / `# WHY:` टिप्पणियां और ADR/RFC उद्धरण कोड से जुड़े फर्स्ट-क्लास नोड बन जाते हैं |
| **Beyond code** | डॉक्स, PDF, इमेज, और वीडियो/ऑडियो सभी एक ही ग्राफ में मैप होते हैं |
| **Local-first** | कोड tree-sitter के साथ लोकली पार्स होता है (कोई LLM नहीं, कुछ भी आपकी मशीन से बाहर नहीं जाता); केवल डॉक्स/मीडिया पर सिमैंटिक पास किसी बैकएंड को कॉल करता है, और वह भी तभी जब आप एक कॉन्फ़िगर करें |

---

## Syag का उपयोग कब करें

जब आपको किसी कोडबेस को केवल पढ़ने भर के बजाय उसे समझना हो, तब ग्राफ का सहारा लें:

| स्थिति | Syag से क्या पूछें |
|---|---|
| किसी अपरिचित प्रोजेक्ट में शामिल होना | "समझाएं कि मुख्य कंपोनेंट्स कैसे जुड़ते हैं।" |
| किसी साझा कंपोनेंट को बदलना | "इसके callers और dependencies को ट्रेस करें।" |
| किसी बग की जांच करना | "इस endpoint और storage के बीच का रास्ता दिखाएं।" |
| पिछले काम पर दोबारा लौटना | "संबंधित design decisions और नोट्स खोजें।" |

---

## पूर्वापेक्षाएं

| आवश्यकता | न्यूनतम | जांचें | इंस्टॉल करें |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(अनुशंसित)* | कोई भी | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(वैकल्पिक)* | कोई भी | `pipx --version` | `pip install pipx` |

**macOS त्वरित इंस्टॉल (Homebrew):**
```bash
brew install python@3.12 uv
```

**Windows त्वरित इंस्टॉल:**
```powershell
winget install astral-sh.uv
```

**Ubuntu/Debian:**
```bash
sudo apt install python3.12 python3-pip pipx
# or install uv:
curl -LsSf https://astral.sh/uv/install.sh | sh
```

---

## Install

> Official source: [TheHalfMoon/Syag](https://github.com/TheHalfMoon/Syag). Use the tagged Git source or [verified release assets](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0). PyPI is not published.

```bash
uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"   # recommended, isolated env (if 'syag' isn't found after, run: uv tool update-shell)
pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"      # alternative
pip install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"       # may need PATH setup, see Troubleshooting below
```

फिर `syag install` एक बार चलाएं। यह पता लगाता है कि आप कौन-सा असिस्टेंट चलाते हैं और स्किल रजिस्टर करता है, इसलिए प्रति-असिस्टेंट कोई सेटअप नहीं है। अपना AI असिस्टेंट खोलें और टाइप करें `/syag .`

अपनी यूज़र प्रोफ़ाइल के बजाय मौजूदा रिपॉज़िटरी में असिस्टेंट स्किल इंस्टॉल करने के लिए,
`--project` जोड़ें:

```bash
syag install --project
syag install --project --platform codex
```

प्रोजेक्ट-स्कोप्ड इंस्टॉल मौजूदा डायरेक्टरी के नीचे लिखते हैं, उदाहरण के लिए
`.claude/skills/syag/SKILL.md` या `.agents/skills/syag/SKILL.md` (साथ ही एक
`references/` साइडकार जिसे स्किल मांग पर लोड करती है), और
कमिट की जा सकने वाली फाइलों के लिए `git add` संकेत प्रिंट करते हैं।
प्रोजेक्ट-स्कोप्ड इंस्टॉल का समर्थन करने वाली प्रति-प्लेटफॉर्म कमांड वही फ्लैग स्वीकार करती हैं,
उदाहरण के लिए `syag claude install --project` या `syag codex install --project`।

> [!TIP]
> `command not found`, Mac/Windows पर `pip` की समस्या, PowerShell कोटिंग, `uvx` उपयोग, git-hook PATH की दिक्कतें, या strict मोड से टकरा रहे हैं? देखें **[Installation](../USER_GUIDE.md)** और **[Troubleshooting](../USER_GUIDE.md)**।

<details>
<summary><b>अपना प्लेटफॉर्म चुनें</b> (20+ असिस्टेंट, विस्तृत करने के लिए क्लिक करें)</summary>

| Platform | Install command |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (auto-detected) or `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (`$syag` के साथ चलाएं) |
| OpenCode | `syag install --platform opencode` |
| Kilo Code | `syag install --platform kilo` |
| GitHub Copilot CLI | `syag install --platform copilot` |
| VS Code Copilot Chat | `syag vscode install` |
| Aider | `syag install --platform aider` |
| OpenClaw | `syag install --platform claw` |
| Factory Droid | `syag install --platform droid` |
| Trae | `syag install --platform trae` |
| Trae CN | `syag install --platform trae-cn` |
| Gemini CLI | `syag install --platform gemini` |
| Hermes | `syag install --platform hermes` |
| Kimi Code | `syag install --platform kimi` |
| Amp | `syag amp install` |
| Agent Skills (cross-framework) | `syag install --platform agents` (alias `--platform skills`) |
| Kiro IDE/CLI | `syag kiro install` |
| Pi coding agent | `syag install --platform pi`, plus `syag pi guard install` for the native guard |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

Codex यूज़र्स को समानांतर एक्सट्रैक्शन के लिए `~/.codex/config.toml` में `[features]` के अंतर्गत `multi_agent = true` की भी ज़रूरत होती है। CodeBuddy वही Agent tool और PreToolUse hook तंत्र उपयोग करता है जो Claude Code करता है। Factory Droid समानांतर subagent डिस्पैच के लिए `Task` tool उपयोग करता है। OpenClaw और Aider अनुक्रमिक एक्सट्रैक्शन उपयोग करते हैं (उन प्लेटफॉर्म्स पर समानांतर एजेंट सपोर्ट अभी शुरुआती है)। Trae समानांतर subagent डिस्पैच के लिए Agent tool उपयोग करता है और `PreToolUse` hooks का समर्थन **नहीं** करता, इसलिए AGENTS.md ही हमेशा-चालू तंत्र है।

`--platform agents` (alias `--platform skills`) जेनेरिक क्रॉस-फ्रेमवर्क [Agent-Skills](https://github.com/anthropics/skills) लोकेशन को लक्षित करता है: स्पेक का यूज़र-ग्लोबल `~/.agents/skills/` (जिसे `npx skills` और स्पेक-अनुरूप फ्रेमवर्क पढ़ते हैं) ग्लोबल इंस्टॉल के लिए, और `./.agents/skills/` किसी प्रोजेक्ट (`--project`) इंस्टॉल के लिए। सादा `syag install` डिज़ाइन से सिंगल-प्लेटफॉर्म (Claude Code) ही रहता है: जब आप चाहते हैं कि स्किल किसी भी ऐसे फ्रेमवर्क द्वारा खोजी जा सके जो `.agents/skills` पढ़ता है, तब नामित `agents` प्लेटफॉर्म उपयोग करें।

Pi के पास कोई `PreToolUse` hook नहीं है, इसलिए `syag pi guard install` एक नेटिव Pi एक्सटेंशन रजिस्टर करता है (Pi के अपने `pi install <package directory>` के ज़रिए) जो Pi के `read`, `grep`, `find` और सर्च-शैली के `bash` कॉल से पहले इंस्टॉल किए गए `syag hook-guard` को चलाता है। फ्रेश/स्टेल ग्राफ निर्णय और `SYAG_HOOK_STRICT=1` वाला प्रति-सेशन-एक-बार इंडेक्स्ड-रीड इनकार उसी नीति से आते हैं, इसलिए Pi, Claude Code के hook व्यवहार से मेल खाता है; मार्गदर्शन एक `<system-reminder source="syag">` स्टीयरिंग संदेश के रूप में आता है। इसके लिए Pi 0.58.4 या नया चाहिए: पुराने संस्करण एक स्टीयरिंग संदेश को समानांतर tool-call बैच के बाकी हिस्से को छोड़ने देते हैं। यह पैकेज Syag इंस्टॉलेशन के भीतर आता है, इसलिए Syag को स्थायी रूप से इंस्टॉल करें (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` या `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, `uvx` नहीं), इंस्टॉल या अपग्रेड के बाद Pi को रीस्टार्ट करें, और इसे `syag pi guard uninstall` से हटाएं। केवल लोकल फाइल लक्ष्यों का निरीक्षण होता है; hook को प्रोजेक्ट के बाहर एक absolute `PATH` प्रविष्टि पर `syag` चाहिए, यह दो-सेकंड, 256 KiB-इन/64 KiB-आउट कॉल तक सीमित है, और fail open होता है। यही पैकेज [Oh My Pi](https://github.com/can1357/oh-my-pi) में भी लोड होता है: `omp plugin install "$(syag pi guard path)"`। रजिस्टर किया गया पथ Python संस्करण और venv रखता है, इसलिए इनमें से कोई भी बदलने के बाद `syag pi guard install` दोबारा चलाएं, और पुरानी प्रविष्टि को `pi remove <old path>` से हटाएं।

> Codex `/syag` के बजाय `$syag` उपयोग करता है।

</details>

<details>
<summary><b>वैकल्पिक एक्स्ट्रा</b> (केवल वही इंस्टॉल करें जिसकी ज़रूरत हो)</summary>

| Extra | यह क्या जोड़ता है | Install |
|---|---|---|
| `pdf` | PDF एक्सट्रैक्शन | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | `.docx` और `.xlsx` सपोर्ट | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Google Sheets रेंडरिंग | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | वीडियो/ऑडियो ट्रांसक्रिप्शन (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | MCP stdio सर्वर | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Neo4j push सपोर्ट | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | FalkorDB push सपोर्ट | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | SVG ग्राफ एक्सपोर्ट | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Leiden समुदाय पहचान (Python < 3.13 पर graspologic; 3.13+ पर नेटिव बैकएंड) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Ollama लोकल इन्फरेंस | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | OpenAI / OpenAI-संगत API | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | Google Gemini API | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | Anthropic Claude API (`--backend claude`, `ANTHROPIC_API_KEY` उपयोग करता है) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (IAM उपयोग करता है, कोई API की नहीं) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT` उपयोग करता है) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | SQL schema एक्सट्रैक्शन | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | लाइव PostgreSQL introspection (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | BYOND DreamMaker `.dm`/`.dme` AST एक्सट्रैक्शन (यदि आपके प्लेटफॉर्म के लिए कोई wheel मेल न खाए तो एक C कंपाइलर + `python3-dev` की ज़रूरत हो सकती है) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Terraform / HCL `.tf`/`.tfvars`/`.hcl` AST एक्सट्रैक्शन | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` AST एक्सट्रैक्शन (अधिक सटीक `calls`/`inherits` एज; अनुपस्थित होने पर regex एक्सट्रैक्टर पर फॉलबैक करता है) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | OCaml `.ml`/`.mli` AST एक्सट्रैक्शन | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` AST एक्सट्रैक्शन | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Robot Framework `.robot`/`.resource` एक्सट्रैक्शन (suites, test cases, keywords, keyword-call और resource/library import एज) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | चीनी query सेगमेंटेशन (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | ऊपर दिया गया सब कुछ | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## अपने असिस्टेंट को हमेशा ग्राफ उपयोग करने के लिए सेट करें

ग्राफ बनाने के बाद अपने प्रोजेक्ट में इसे एक बार चलाएं:

अपने प्रोजेक्ट में `syag <platform> install` एक बार चलाएं, उदाहरण के लिए `syag claude install` या `syag codex install` (या `syag install --platform <name>`)।

यह एक छोटी कॉन्फ़िग फाइल लिखता है जो आपके असिस्टेंट को बताती है कि कोडबेस के सवालों के लिए नॉलेज ग्राफ से सलाह ले, पूरी रिपोर्ट पढ़ने या कच्ची फाइलें grep करने के बजाय `syag query "<question>"` जैसी scoped query को प्राथमिकता दे।

- **Hook प्लेटफॉर्म** (Claude Code, Gemini CLI): सर्च-शैली के tool कॉल से पहले (और Claude Code पर, Read/Glob tools के ज़रिए स्रोत फाइलों को एक-एक करके पढ़ने से पहले) एक hook अपने आप चलता है और आपके असिस्टेंट को ग्राफ पथ की ओर प्रेरित करता है।
- **Instruction-file प्लेटफॉर्म** (Codex, OpenCode, Cursor, आदि): स्थायी इंस्ट्रक्शन फाइलें (`AGENTS.md`, `.cursor/rules/`, आदि) वही query-first मार्गदर्शन प्रदान करती हैं।

`GRAPH_REPORT.md` व्यापक आर्किटेक्चर समीक्षा के लिए अब भी उपलब्ध है।

हर प्लेटफॉर्म वास्तव में कौन-सी फाइलें लिखता है (CodeBuddy की `CODEBUDDY.md` + `PreToolUse` hooks, Codex की `AGENTS.md`, Kilo का नेटिव `.kilo` प्लगइन, Cursor का `alwaysApply` नियम, इत्यादि) यह **[Always-on setup](../USER_GUIDE.md)** में शामिल है।

सभी प्लेटफॉर्म से syag को एक साथ हटाने के लिए: `syag uninstall` (`syag-out/` को भी हटाने के लिए `--purge` जोड़ें)। या प्रति-प्लेटफॉर्म कमांड उपयोग करें (उदा. `syag claude uninstall`)।

### CLI स्किल या MCP इंस्ट्रक्शन?

`syag install` द्वारा इंस्टॉल की गई इंस्ट्रक्शन और किसी Syag MCP कनेक्शन के साथ दी गई इंस्ट्रक्शन एक ग्राफ को query करने के अलग-अलग तरीके बताती हैं:

| Setup | उपयोग करने योग्य मार्गदर्शन | Query पहुंच |
|---|---|---|
| लोकल CLI और इंस्टॉल की गई असिस्टेंट स्किल | `syag install` द्वारा लिखी गई प्लेटफॉर्म इंस्ट्रक्शन | लोकल ग्राफ (डिफ़ॉल्ट रूप से `syag-out/`) के विरुद्ध `syag query`, `syag path`, और `syag explain` चलाएं। |
| जुड़ा हुआ Syag MCP सर्वर | कनेक्शन की इंस्ट्रक्शन और उस सर्वर द्वारा सूचीबद्ध tools | उस कनेक्शन द्वारा सर्व किए गए ग्राफ के विरुद्ध सूचीबद्ध MCP tools कॉल करें। Tool नाम और विवरण सर्वर से आते हैं। |

दोनों व्यापक स्रोत सर्च से पहले scoped ग्राफ queries को प्रोत्साहित करते हैं। उन इंस्ट्रक्शन को चुनें जो उन tools से मेल खाती हों जिन तक आपका असिस्टेंट वास्तव में पहुंच सकता है; कोई भी ब्लॉक आपके असिस्टेंट की इंस्ट्रक्शन फाइलों के लिए कोई सार्वभौमिक प्राथमिकता नियम स्थापित नहीं करता। यदि आप दोनों इंटीग्रेशन उपयोग करते हैं, तो पहचानें कि प्रत्येक कौन-सा ग्राफ query करता है और `AGENTS.md` में दो बिना-शर्त इंस्ट्रक्शन ब्लॉक कॉपी करने के बजाय एक प्राथमिक query पथ चुनें।

`syag install` लोकल असिस्टेंट इंटीग्रेशन इंस्टॉल करता है; यह MCP कनेक्शन स्थापित नहीं करता। किसी MCP क्लाइंट को अपने जुड़े सर्वर का उपयोग करने के लिए लोकल CLI queries चलाने की ज़रूरत नहीं होती। एक लोकली होस्ट किया गया सर्वर अब भी अपनी Syag इंस्टॉलेशन और ग्राफ की ज़रूरत रखता है, जबकि एक होस्ट किया गया कनेक्शन ऐसा ग्राफ सर्व कर सकता है जो क्लाइंट की वर्किंग डायरेक्टरी में मौजूद नहीं है। यदि अपेक्षित tools गायब हैं, तो दूसरे सेटअप की इंस्ट्रक्शन को विनिमेय मानने के बजाय संबंधित CLI इंस्टॉलेशन या MCP कनेक्शन जांचें।

---

## अपने एजेंट को MCP के ज़रिए कनेक्ट करें

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Tool | यह क्या करता है |
|---|---|
| `query_graph` | सहज भाषा में कोई सवाल पूछें, संबंधित subgraph वापस पाएं |
| `shortest_path` | ट्रेस करें कि दो नोड कैसे जुड़ते हैं |
| `get_node` / `get_neighbors` | किसी नोड और वह किससे जुड़ता है, उसे देखें |
| `get_community` / `god_nodes` | पहचाने गए क्लस्टर और सबसे अधिक जुड़े हब |
| `get_section` | ग्राफ के किसी लेबल किए गए क्षेत्र को पढ़ें |
| `graph_stats` | ग्राफ का आकार, भाषाएं, और एज विभाजन |

सर्वर PR टूलिंग भी एक्सपोज़ करता है (`list_prs`, `get_pr_impact`, `triage_prs`) ताकि आपका एजेंट ग्राफ कॉन्टेक्स्ट के साथ pull requests की समीक्षा कर सके।

---

## रिपोर्ट में क्या है

`GRAPH_REPORT.md` व्यापक आर्किटेक्चर समीक्षा के लिए सबसे अधिक जुड़े कंपोनेंट्स, सबसिस्टम, और प्रमुख पथों का सारांश देता है। ग्राफ कैसे बनता है और इसमें क्या होता है: **[How syag works](../USER_GUIDE.md)**।

---

## यह कौन-सी फाइलें संभालता है: ~40 भाषाएं

syag tree-sitter AST के साथ ~40 प्रोग्रामिंग भाषाओं को लोकली पार्स करता है, और डॉक्स, PDF, इमेज, और ऑडियो/वीडियो को एक वैकल्पिक सिमैंटिक पास के ज़रिए मैप करता है। पूरी सूची: **[Supported inputs](../USER_GUIDE.md)**।

---

## सामान्य कमांड

```bash
/syag .                        # build graph for current folder
/syag ./docs --update          # re-extract only changed files
/syag . --cluster-only         # rerun clustering without re-extracting
/syag . --cluster-only --resolution 1.5      # more granular subsystems
/syag . --cluster-only --exclude-hubs 99     # suppress utility super-hubs from most-connected-component rankings
/syag . --no-viz               # skip the HTML, just the report + JSON
/syag . --wiki                 # build a markdown wiki from the graph
syag export callflow-html      # Mermaid architecture/call-flow HTML (auto-regenerates on every git commit if hook is installed)

/syag query "what connects auth to the database?"
/syag path "UserService" "DatabasePool"
/syag explain "RateLimiter"

/syag add https://arxiv.org/abs/1706.03762   # fetch a paper and add it
/syag add <youtube-url>                       # transcribe and add a video

syag hook install              # auto-rebuild on commit + branch checkout (run `syag update .` after `git pull`: see "Recommended workflow" below)
syag merge-graphs a.json b.json              # combine two graphs

syag prs                       # PR dashboard: CI state, review status, worktree mapping
syag prs 42                    # deep dive on PR #42 with graph impact
syag prs --triage              # AI ranks your review queue (uses whatever backend is configured)
syag prs --conflicts           # PRs sharing graph subsystems: merge-order risk
```

नीचे [पूर्ण कमांड संदर्भ](#full-command-reference) देखें।

---

## फाइलों को नज़रअंदाज़ करना

syag `.gitignore` का सम्मान करता है और `--exclude` पैटर्न तथा एक प्रोजेक्ट `.syagignore` का समर्थन करता है। विवरण: **[Configuration](../USER_GUIDE.md)**।

## Project configuration

स्कैन रूट में एक `.syagrc` बनाएं, उन सेटिंग्स के लिए जो किसी एक रन के बजाय प्रोजेक्ट से संबंधित हैं। प्रति पंक्ति एक `key=value`; `#` से शुरू होने वाली पंक्तियां टिप्पणियां हैं।

**अस्पष्ट एक्सटेंशन।** कुछ एक्सटेंशन अलग-अलग प्रोजेक्ट में अलग-अलग भाषाएं मतलब रखते हैं: `.inc` pfSense पर PHP है, Delphi ट्री में Pascal, और अन्यत्र SQL या असेंबली; `.h` C या C++ है; `.m` Objective-C या MATLAB है। syag को एक ग्लोबल डिफ़ॉल्ट चुनना ही पड़ता है, और जब वह गलत चुनता है तो फाइल विफल नहीं होती: यह गलत भाषा के रूप में पार्स होती है और मुट्ठी भर आनुषंगिक नोड देती है, इसलिए ग्राफ भरा हुआ दिखता है जबकि असली सिंबल गायब रहते हैं। घोषित करें कि आपके रेपो में एक्सटेंशन का क्या मतलब है:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

यह घोषणा वर्गीकरण, एक्सट्रैक्टर चयन, grammar और resolution, imports, `syag watch`, और AST कैश (किसी अलग भाषा के तहत दोबारा पार्स की गई फाइल पुरानी प्रविष्टि कभी दोबारा उपयोग नहीं करती) के माध्यम से प्रवाहित होती है, और वही `.syagrc` `extract`, `update`, hooks, MCP सर्वर, और `/syag` स्किल द्वारा पढ़ा जाता है। किसी टाइपो की रिपोर्ट stderr पर एक बार की जाती है और स्कैन डिफ़ॉल्ट के साथ जारी रहता है। घोषणाएं कैशिंग, इंक्रीमेंटल रीबिल्ड, और import resolution के साथ कैसे इंटरैक्ट करती हैं: **[Configuration](../USER_GUIDE.md)**।

---

## टीम सेटअप

ग्राफ को कमिट या साझा करें ताकि आपकी पूरी टीम एक ही कॉन्टेक्स्ट query करे, और ग्राफ कॉन्टेक्स्ट के साथ pull requests की समीक्षा करें। देखें **[Share context with your team](../USER_GUIDE.md)** और **[Review pull requests](../USER_GUIDE.md)**।

---

## ग्राफ को सीधे उपयोग करना

अपने AI असिस्टेंट के अलावा, `graph.json` को सीधे CLI से `syag query`, `syag path`, और `syag explain` के साथ query करें। कई नोड से मेल खाने वाले नाम को अनुमान लगाने के बजाय उम्मीदवारों की सूची के साथ अस्वीकार कर दिया जाता है। स्क्रिप्ट्स परिणाम को exit code से पढ़ सकती हैं: `0` एक उत्तर, `3` एक अस्पष्ट नाम, `4` कोई मेल खाता नोड नहीं। देखें **[Ask better graph questions](../USER_GUIDE.md)** और **[query reference](../USER_GUIDE.md)**।

---

## एनवायरनमेंट वेरिएबल

बैकएंड, API कीज़, hook व्यवहार, और ट्यूनिंग एनवायरनमेंट वेरिएबल द्वारा नियंत्रित होते हैं। पूरी तालिका: **[Configuration](../USER_GUIDE.md)**।

---

## गोपनीयता

- **कोड फाइलें**: tree-sitter के ज़रिए लोकली प्रोसेस होती हैं। कुछ भी आपकी मशीन से बाहर नहीं जाता। केवल-कोड वाले corpus के लिए किसी API की की ज़रूरत नहीं: `syag extract` पूरी तरह ऑफ़लाइन चलता है। मिश्रित रेपो पर, केवल कोड को इंडेक्स करने और उन डॉक्स/PDF/इमेज को छोड़ने के लिए जिन्हें अन्यथा LLM की ज़रूरत होती, `--code-only` जोड़ें।
- **वीडियो / ऑडियो**: faster-whisper के साथ लोकली ट्रांसक्राइब होते हैं। कुछ भी आपकी मशीन से बाहर नहीं जाता।
- **डॉक्स, PDF, इमेज**: सिमैंटिक एक्सट्रैक्शन के लिए आपके AI असिस्टेंट को भेजे जाते हैं (`/syag` स्किल के ज़रिए, आपके IDE सेशन में जो भी मॉडल चलता है उसका उपयोग करके)। हेडलेस `syag extract` के लिए `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), एक चालू Ollama इंस्टेंस (`OLLAMA_BASE_URL`), मानक provider chain के ज़रिए AWS क्रेडेंशियल (Bedrock - कोई API की की ज़रूरत नहीं, IAM उपयोग करता है), या `claude` CLI बाइनरी (Claude Code - कोई API की की ज़रूरत नहीं, आपकी Claude सदस्यता उपयोग करता है) चाहिए। `--dedup-llm` फ्लैग वही की उपयोग करता है।
- **Data residency**: `syag extract` अपने आप पता लगाता है कि कौन-सा provider उपयोग करना है, इस आधार पर कि कौन-सी API की सेट है (प्राथमिकता: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama)। data-residency आवश्यकताओं वाले कोड के लिए, `--backend ollama` (पूरी तरह लोकल) उपयोग करें या एक स्पष्ट `--backend` फ्लैग पास करें। Kimi (`MOONSHOT_API_KEY`) चीन में Moonshot AI सर्वर पर रूट करता है।
- **कोई telemetry नहीं**, कोई उपयोग ट्रैकिंग नहीं, कोई analytics नहीं।
- **Query logging**: हर `syag query`, `syag path`, `syag explain`, और MCP `query_graph` कॉल को `~/.cache/syag-queries.log` में JSON Lines फॉर्मेट में लॉग किया जाता है (timestamp, question, corpus, लौटाए गए nodes, duration)। पूर्ण subgraph उत्तर डिफ़ॉल्ट रूप से संग्रहीत **नहीं** किए जाते। ऑप्ट-आउट करने के लिए `SYAG_QUERY_LOG_DISABLE=1` सेट करें, या कोड पथ को निष्क्रिय किए बिना चुप करने के लिए `SYAG_QUERY_LOG=/dev/null`।

---

## Troubleshooting

सामान्य इंस्टॉल और एक्सट्रैक्शन समस्याएं और उनके समाधान: **[Troubleshooting](../USER_GUIDE.md)**।

---

## पूर्ण कमांड संदर्भ

हर कमांड और फ्लैग, उदाहरणों के साथ: **[CLI reference](../USER_GUIDE.md)**।

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.

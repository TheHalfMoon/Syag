# Syag — त्वरित शुरुआत

Syag स्थानीय स्रोत कोड और दस्तावेज़ों को डेवलपर और कोडिंग सहायकों के लिए खोज योग्य ज्ञान ग्राफ़ में बदलता है।

## इंस्टॉलेशन

Git और uv इंस्टॉल करें। पैकेज अभी PyPI पर प्रकाशित नहीं है; आधिकारिक स्रोत का उपयोग करें।

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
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

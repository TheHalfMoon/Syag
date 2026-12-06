# Syag — Γρήγορη εκκίνηση

Το Syag μετατρέπει τοπικό πηγαίο κώδικα και έγγραφα σε γράφο γνώσης με δυνατότητα αναζήτησης για προγραμματιστές και βοηθούς κώδικα.

## Εγκατάσταση

Εγκαταστήστε Git και uv. Το πακέτο δεν έχει ακόμη δημοσιευτεί στο PyPI· χρησιμοποιήστε την επίσημη πηγή.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Τοπική ανάλυση

Στον κατάλογο του έργου ορίστε το backend σε none. Η ανάλυση κώδικα δεν χρειάζεται μοντέλο ή πληρωμένο API.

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

## Αναζήτηση και ενσωμάτωση

Αντικαταστήστε τα ονόματα συναρτήσεων με αυτά του έργου σας και επιλέξτε μόνο την κατάλληλη ενσωμάτωση. Επαληθεύστε τα αποτελέσματα.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Περισσότερες πληροφορίες

Για έγγραφα μπορείτε να ρυθμίσετε τοπικό Ollama. Ο πλήρης οδηγός καλύπτει MCP, εξαγωγές, ενημερώσεις και ιδιωτικότητα. Ο ιστότοπος και η φιλοξενούμενη υπηρεσία δεν περιλαμβάνονται ακόμη.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

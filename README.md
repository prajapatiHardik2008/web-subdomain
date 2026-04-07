# 🌐 Web-Subdomain Finder (DNS Enumerator)

A high-speed **Subdomain Enumeration** tool developed in Python using the `socket` library. This tool operates at the **DNS layer**, allowing for rapid identification of live subdomains by resolving their IP addresses without the overhead of full HTTP handshakes.

---

## 🚀 Features
- **Protocol Independent:** Works for any service (HTTP, FTP, SSH, etc.) because it queries DNS records directly.
- **Fast Execution:** Uses `socket.gethostbyname()` for quick resolution.
- **Clean Output:** Displays the discovered Subdomain alongside its resolved IP address.
- **Error Handling:** Gracefully handles `socket.gaierror` for non-existent domains.

---

## 🛠️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/prajapatiHardik2008/web-subdomain.git](https://github.com/prajapatiHardik2008/web-subdomain.git)
   cd web-subdomain
   💻 Usage
Run the script providing the target domain and your subdomain wordlist:

Bash
python web-subdomain.py <target-domain> <wordlist-file>
Example:
Bash
python web-subdomain.py google.com subdomains.txt
📊 Sample Output
Results from a live scan on google.com:

Plaintext
[www.google.com](https://www.google.com) Found ! , IP :- 142.251.154.119
mail.google.com Found ! , IP :- 142.251.222.69
blog.google.com Found ! , IP :- 142.251.220.73
ns1.google.com Found ! , IP :- 216.239.32.10
...
ads.google.com Found ! , IP :- 216.58.203.14
research.google.com Found ! , IP :- 142.250.195.78

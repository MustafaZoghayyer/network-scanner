# Network Scanner / ماسح الشبكة

A modern, Python-based network discovery tool that uses ARP requests to find active devices on a local network. Displays IP addresses, MAC addresses, and vendor information.

أداة بايثون حديثة لاكتشاف الأجهزة على الشبكة المحلية باستخدام طلبات ARP. تعرض عناوين IP وعناوين MAC ومعلومات المصنع.

## Features / المميزات

- 🔍 **ARP-based scanning** - Fast and reliable network discovery / مسح عبر ARP سريع وموثوق
- 📊 **Multiple output formats** - Table, JSON, and CSV / صيغ إخراج متعددة: جدول، JSON، CSV
- 🏷️ **MAC vendor lookup** - Identify device manufacturers from MAC addresses / معرفة مصنع الجهاز من عنوان MAC
- ⚙️ **Configurable timeout** - Adjust scan speed vs. thoroughness / مهلة قابلة للتعديل
- 📝 **Verbose mode** - Detailed output for debugging / وضع تفصيلي لتصحيح الأخطاء
- 🔐 **Cross-platform** - Works on Linux, macOS, and Windows / يدعم لينكس، macOS، ويندوز

## Installation / التثبيت

### Prerequisites / المتطلبات الأساسية

- Python 3.7+
- Root/Administrator privileges (required for raw socket access) / صلاحيات مسؤول (مطلوبة للوصول إلى المقابس الخام)

### Install dependencies / تثبيت dependencies

```bash
pip install scapy
```

Or install from requirements / أو تثبيت من ملف المتطلبات:

```bash
pip install -r requirements.txt
```

## Usage / الاستخدام

### Basic scan / مسح أساسي

```bash
# Scan a network range (CIDR notation)
sudo python network_scanner.py -r 192.168.1.0/24

# Scan a single IP
sudo python network_scanner.py -r 192.168.1.5
```

### Advanced options / خيارات متقدمة

```bash
# Custom timeout (default: 2 seconds)
sudo python network_scanner.py -r 192.168.1.0/24 -t 3

# JSON output
sudo python network_scanner.py -r 192.168.1.0/24 -o json

# CSV output
sudo python network_scanner.py -r 192.168.1.0/24 -o csv

# Verbose mode
sudo python network_scanner.py -r 192.168.1.0/24 -v

# Skip vendor lookup
sudo python network_scanner.py -r 192.168.1.0/24 --no-vendor
```

### Help / المساعدة

```bash
python network_scanner.py -h
```

## Output Examples / أمثلة المخرجات

### Table Format (Default) / تنسيق الجدول (الافتراضي)

```
Network Scanner - ARP-based Network Discovery
==================================================
[*] Scanning network: 192.168.1.0/24
[*] Timeout: 2s
[+] Found: 192.168.1.1 - 00:1a:2b:3c:4d:5e
[+] Found: 192.168.1.5 - 00:1a:2b:3c:4d:5f
[*] Scan complete. Found 2 device(s)

IP Address          MAC Address            Vendor
----------------------------------------------------------------------
192.168.1.1         00:1a:2b:3c:4d:5e      Cisco
192.168.1.5         00:1a:2b:3c:4d:5f      Apple
```

### JSON Format / تنسيق JSON

```json
[
  {
    "ip": "192.168.1.1",
    "mac": "00:1a:2b:3c:4d:5e",
    "vendor": "Cisco"
  },
  {
    "ip": "192.168.1.5",
    "mac": "00:1a:2b:3c:4d:5f",
    "vendor": "Apple"
  }
]
```

### CSV Format / تنسيق CSV

```csv
IP Address,MAC Address,Vendor
192.168.1.1,00:1a:2b:3c:4d:5e,Cisco
192.168.1.5,00:1a:2b:3c:4d:5f,Apple
```

## Requirements / المتطلبات

- Python 3.7+
- scapy >= 2.5.0

See [requirements.txt](requirements.txt) for details. / انظر ملف [requirements.txt](requirements.txt) للمزيد من التفاصيل.

## Permissions / الصلاحيات

**This tool requires root/administrator privileges** because it sends raw ARP packets:

**هذه الأداة تتطلب صلاحيات مسؤول** لأنها ترسل حزم ARP خام:

- **Linux/macOS**: Run with `sudo` / شغّل باستخدام `sudo`
- **Windows**: Run Command Prompt or PowerShell as Administrator / شغّل موجه الأوامر أو PowerShell كمسؤول

## How It Works / كيف تعمل الأداة

1. Creates an ARP request packet for the target IP range / تنشئ حزمة طلب ARP لنطاق IP المستهدف
2. Wraps it in an Ethernet frame with broadcast destination (ff:ff:ff:ff:ff:ff) / تلفّها في إطار إيثرنت باتجاه البث
3. Sends the packet and waits for responses / ترسل الحزمة وتنتظر الردود
4. Parses responses to extract IP and MAC addresses / تحلل الردود لاستخراج عناوين IP و MAC
5. Looks up MAC vendors using OUI database / تبحث عن مصنعي MAC باستخدام قاعدة بيانات OUI
6. Displays results in the selected format / تعرض النتائج بالصيغة المختارة

## Supported Vendors / المصنّعون المدعومون

The tool includes a built-in OUI database covering major vendors:
تضم الأداة قاعدة بيانات MUI مدمجة تغطي الشركات الكبرى:

- Apple / آبل
- Cisco / سيسكو
- Dell / ديل
- HP / إتش بي
- Microsoft / مايكروسوفت
- VMware / في إم وير
- VirtualBox / فيرتشوال بوكس
- QEMU/KVM / كيو إي إم يو / كي في إم
- And many more... / والعديد غيرها...

## License / الرخصة

MIT License - see [LICENSE](LICENSE) for details. / رخصة MIT - انظر ملف [LICENSE](LICENSE) للتفاصيل.

## Contributing / المساهمة

Contributions are welcome! Please feel free to submit a Pull Request.

مساهماتكم مرحب بها! يرجى إرسال Pull Request دون تردد.

## Author / الكاتب

Created as an improved version of a basic ARP scanner.
تم إنشاؤها كنسخة محسّنة من ماسح ARP الأساسي.
# 1. الكلاس الأب (العام لكل الأدوات)
class Tool:
    def __init__(self, name, version):
        self.name = name
        self.version = version
        
    def run(self):
        print(f"🚀 Starting the tool: {self.name} (v{self.version})...")

# -------------------------------------------------------------
# 2. الكلاس الابن (يرث من Tool)
class PortScanner(Tool):
    def __init__(self, name, version, target_ip):
        # استدعاء دالة بناء الأب لتخزين الاسم والإصدار
        super().__init__(name, version)
        # إضافة الخاصية الجديدة الخاصة بفاحص المنافذ
        self.target_ip = target_ip
        
    # دالة خاصة بالابن فقط لإجراء الفحص
    def scan(self):
        print(f"🔍 Scanning target IP: {self.target_ip} using {self.name}...")

# -------------------------------------------------------------
# 3. تجربة تشغيل الأداة
if __name__ == '__main__':
    # إنشاء كائن من أداة فحص المنافذ
    my_scanner = PortScanner(name="Nmap_Python", version="2.4", target_ip="192.168.1.1")
    
    # تشغيل الدالة الموروثة من الأب
    my_scanner.run()  # المخرج: 🚀 Starting the tool: Nmap_Python (v2.4)...
    
    # تشغيل الدالة الخاصة بالابن
    my_scanner.add_scan = my_scanner.scan()  # المخرج: 🔍 Scanning target IP: 192.168.1.1 using Nmap_Python...
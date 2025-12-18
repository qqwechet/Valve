import os, sys, time, random

# ===== 颜色 =====
try:
    from colorama import init, Fore, Back, Style
    init(autoreset=True)
    GREEN = Fore.GREEN
    BLUE = Back.BLUE + Fore.WHITE
except:
    GREEN = BLUE = ""
    Style = type("Style", (), {"RESET_ALL": ""})

LANG = "EN"   # 默认英文

# ===== 工具 =====
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def beep():
    try:
        if os.name == "nt":
            import winsound
            winsound.Beep(800, 150)
        else:
            print("\a", end="")
    except:
        pass

def slow(text, d=0.03):
    for c in text:
        print(GREEN + c, end="", flush=True)
        time.sleep(d)
    print()

# ===== 语言切换 =====
def boot_language():
    global LANG
    clear()
    print(GREEN + "windo boot loader")
    print(GREEN + "Type ZH-S for Chinese system")
    print(GREEN + "Press ENTER to continue")
    k = input("> ").strip().upper()
    if k == "ZH-S":
        LANG = "ZH"

# ===== BIOS =====
def bios_setup():
    clear()
    print(GREEN + "CMOS Setup Utility")
    print("=" * 30)
    print("CPU Type      : Intel 80486DX")
    print("Base Memory   : 640 KB")
    print("Extended Mem  : 32768 KB")
    print("Boot Sequence : C:, A:")
    print()
    print("Press F10 to Save & Exit")
    while True:
        if input().upper() == "F10":
            break

# ===== POST =====
def post():
    clear()
    beep()
    slow("Phoenix BIOS Version 4.0 Release 6.0")
    slow("Press DEL to enter SETUP")
    time.sleep(0.5)

    try:
        if input("> ").upper() == "DEL":
            bios_setup()
    except:
        pass

    slow("CPU = Intel(R) 80486DX @ 66MHz")
    slow(f"Memory Test : {random.randint(16384, 65536)} KB OK")
    slow("Booting from C:\\")
    time.sleep(1)

# ===== 蓝屏 =====
def bluescreen_loop():
    while True:
        clear()
        print(BLUE)
        if LANG == "ZH":
            print("检测到严重错误，系统已停止运行。")
            print("系统将在 5 秒后重新启动")
        else:
            print("A problem has been detected and system has been shut down.")
            print("System will restart in 5 seconds")

        for i in range(5, 0, -1):
            print(f"\r{i}", end="", flush=True)
            time.sleep(1)

# ===== 假键盘失效 =====
def fake_keyboard_dead():
    clear()
    if LANG == "ZH":
        print(GREEN + "键盘错误或键盘不存在")
        print(GREEN + "按 F1 继续（无响应）")
    else:
        print(GREEN + "Keyboard error or no keyboard present")

    t = 0
    try:
        while True:
            print(GREEN + f"\rSystem idle {t}s", end="", flush=True)
            time.sleep(1)
            t += 1
    except KeyboardInterrupt:
        pass

# ===== DOS / windo =====
def dos():
    clear()
    if LANG == "ZH":
        print(GREEN + "windo 1.1 中文版")
        print("(C) windo System\n")
    else:
        print(GREEN + "windo 1.1")
        print("(C) windo System\n")

    while True:
        cmd = input(GREEN + f"{os.getcwd()}> " + Style.RESET_ALL).strip()
        if not cmd:
            continue

        p = cmd.split()
        c = p[0].upper()

        if c == "HELP":
            if LANG == "ZH":
                print(GREEN + "HELP CLS DIR CD TIME DATE ECHO EXIT CRASH FREEZE VER")
            else:
                print(GREEN + "HELP CLS DIR CD TIME DATE ECHO EXIT CRASH FREEZE VER")

        elif c == "VER":
            print(GREEN + "windo version 1.1")

        elif c == "CLS":
            clear()

        elif c == "DIR":
            for f in os.listdir():
                print(GREEN + f)

        elif c == "CD":
            try:
                os.chdir(p[1])
            except:
                print(GREEN + ("路径错误" if LANG=="ZH" else "Path error"))

        elif c == "TIME":
            print(GREEN + time.strftime("%H:%M:%S"))

        elif c == "DATE":
            print(GREEN + time.strftime("%Y-%m-%d"))

        elif c == "ECHO":
            print(GREEN + " ".join(p[1:]))

        elif c == "FREEZE":
            fake_keyboard_dead()

        elif c == "CRASH":
            bluescreen_loop()

        elif c == "EXIT":
            print(GREEN + ("系统已停止" if LANG=="ZH" else "System halted"))
            time.sleep(1)
            sys.exit()

        else:
            print(GREEN + ("不是内部或外部命令" if LANG=="ZH" else "Bad command"))

# ===== 主入口 =====
if __name__ == "__main__":
    boot_language()
    post()
    dos()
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

# ===== BIOS SETUP =====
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
        k = input("> ").upper()
        if k == "DEL":
            bios_setup()
    except:
        pass

    slow("CPU = Intel(R) 80486DX @ 66MHz")
    slow(f"Memory Test : {random.randint(16384, 65536)} KB OK")
    slow("Detecting IDE Primary Master ... OK")
    slow("Booting from C:\\")
    time.sleep(1)

# ===== 蓝屏（可循环）=====
def bluescreen_loop():
    while True:
        clear()
        print(BLUE)
        print("A problem has been detected and DOS has been shut down.")
        print()
        print("FATAL_EXCEPTION 0E at 0028:C0011E36")
        print("PAGE_FAULT_IN_NONPAGED_AREA")
        print()
        print("System will restart automatically in 5 seconds...")

        for i in range(5, 0, -1):
            print(f"\rRebooting in {i} ", end="", flush=True)
            time.sleep(1)

        clear()
        print("Restarting system...")
        beep()
        time.sleep(1)

# ===== 假键盘失效 =====
def fake_keyboard_dead():
    clear()
    print(GREEN + "Keyboard error or no keyboard present")
    print(GREEN + "Press F1 to continue")
    print()
    print(GREEN + "(No response...)")
    t = 0
    try:
        while True:
            print(GREEN + f"\rSystem idle {t}s", end="", flush=True)
            time.sleep(1)
            t += 1
    except KeyboardInterrupt:
        clear()
        print(GREEN + "System recovered.")
        time.sleep(1)

# ===== DOS =====
def dos():
    clear()
    print(GREEN + "Microsoft DOS [Version 6.22]")
    print("(C) Copyright Microsoft Corp 1981-1994\n")

    while True:
        cmd = input(GREEN + f"{os.getcwd()}> " + Style.RESET_ALL).strip()
        if not cmd:
            continue

        p = cmd.split()
        c = p[0].upper()

        if c == "HELP":
            print(GREEN + "HELP CLS DIR CD TIME DATE ECHO EXIT CRASH FREEZE")
        elif c == "CLS":
            clear()
        elif c == "DIR":
            for f in os.listdir():
                print(GREEN + f)
        elif c == "CD":
            try:
                os.chdir(p[1])
            except:
                print(GREEN + "路径错误")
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
            print(GREEN + "System halted.")
            time.sleep(1)
            sys.exit()
        else:
            print(GREEN + f"'{c}' 不是内部或外部命令")

# ===== 主入口 =====
if __name__ == "__main__":
    post()
    dos()
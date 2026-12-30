# -*- coding: utf-8 -*-
"""第4章 ARM 汇编语言程序设计 （36 题，Q103-Q130、Q273-Q280）"""

QUESTIONS = [
    {
        "id": "Q103", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-01", "type": "single", "tag": "core",
        "stem": "在课程使用的 ARM 汇编器（armasm）中，一条含指令的语句通常采用哪种格式？注释以什么符号开始？",
        "options": [
            "[标号] <指令|伪指令|指示命令> [操作数]；注释以分号 <code>;</code> 开头",
            "[标号] <指令>；注释以双斜杠 <code>//</code> 开头",
            "必须每行顶格写指令；注释以 <code>#</code> 开头",
            "必须写行号；注释以 <code>%</code> 开头"
        ],
        "answer": 0,
        "explanation": "常见格式为 [标号] 指令 [操作数] [;注释]。标号通常顶格书写，指令前留空白。其他汇编器的语法可能不同。\n例如 Loop 是循环入口符号，后面的 SUBS 是操作码，寄存器和立即数是操作数。注释仅帮助阅读，不产生机器指令。",
        "source": "S17:p.3-4"
    },
    {
        "id": "Q104",
        "chapter": "ch04",
        "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-01",
        "type": "single",
        "tag": "core",
        "stem": "表首地址为 0x20001000，定义 <code>Table DCD 7,9,11</code>。正常执行 <code>LDR R0,=Table</code> 与 <code>LDR R1,[R0,#4]</code> 后，R0、R1 分别为多少？",
        "options": [
            "7、9",
            "0x20001000、9",
            "0x20001004、9",
            "0x20001000、11"
        ],
        "answer": 1,
        "explanation": "Table 是第一个字的地址。等号形式把地址装入 R0，三个 32 位元素的字节偏移依次为 0、4、8。\n第二条按偏移 4 取到第二项 9。方括号后没有感叹号，也没有后索引，故 R0 保持表首地址。",
        "source": "S17:p.16,28 · S13:p.13,46 · S136[00:42:02]"
    },
    {
        "id": "Q105",
        "chapter": "ch04",
        "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-01",
        "type": "judge",
        "tag": "core",
        "stem": "按 armasm 语法，<code>Msg DCB \"Hi\"</code> 只定义两个字符字节。若要求显式存放 C 字符串结束符，还须补上一个零字节。",
        "options": [
            "正确",
            "错误"
        ],
        "answer": 0,
        "explanation": "DCB 按给出的字符串逐字节分配，H 与 i 共占两字节。要让按零结尾扫描的程序可靠停止，可以写成 Msg DCB \"Hi\",0。\n下一对象恰好对齐所产生的空隙没有字符串语义。不能把可能出现的填充字节当成显式结束符。",
        "source": "S17:p.14,26 · S01:p.25-26 · S136[00:18:54]"
    },
    {
        "id": "Q106",
        "chapter": "ch04",
        "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-01",
        "type": "single",
        "tag": "core",
        "stem": "照课件例 3，<code>Table DCD 9,5,3,1,2</code> 后紧接 <code>Length DCD (Length-Table)</code>，中间没有填充。读出 Length 中的值再逻辑右移 2 位，移位前、后分别得到什么？",
        "options": [
            "5 和 1",
            "20 和 5",
            "24 和 6",
            "20 和 80"
        ],
        "answer": 1,
        "explanation": "两个标号相减得到相隔的字节数。表中有 5 个字，每个 4 字节，所以 Length 中存 20。Length 自己不属于表，不能多算一个字。\n将字节长度逻辑右移 2 位相当于除以 4，得到循环需要的元素个数 5。",
        "source": "S17:p.16,29 · S12:p.15"
    },
    {
        "id": "Q107", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-01", "type": "single", "tag": "trap",
        "stem": "在课程的 ARM 汇编语法中，分配字节、分配 32 位字分别用什么数据定义指示命令？对应简写是什么？",
        "options": [
            "DCB（=）和 DCD（&）",
            "DCD（&）和 DCB（=）",
            "DCW（%）和 DCD（=）",
            "SPACE（&）和 DCB（%）"
        ],
        "answer": 0,
        "explanation": "DCB 每项分配一个字节，简写为 =。DCD 每项分配一个 32 位字，简写为 &。SPACE 按字节数保留空间，简写为 %。\n比较定义同一个数 1 时占多少空间。DCB 通常占一个字节，DCW 占两个，DCD 占四个，另需计入可能的对齐填充。",
        "source": "S17:p.14,16,19 · S136[00:26:52]"
    },
    {
        "id": "Q108", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-01", "type": "single", "tag": "core",
        "stem": "在数据定义命令 <code>DCW/DCWU</code> 和 <code>DCD/DCDU</code> 中，结尾多出来的字母 <code>U</code> 的含义是（ ）。",
        "options": [
            "无符号整数（Unsigned）",
            "非严格边界对齐（Unaligned）",
            "用户模式专用（User）",
            "未初始化（Uninitialized）"
        ],
        "answer": 1,
        "explanation": "DCW 严格半字对齐、DCWU 不严格半字对齐；DCD 严格字对齐、DCDU 不严格字对齐。\n若当前位置未对齐，普通定义可能先填充再放数据。带 U 的定义可紧接前面的数据，后续访问时仍要考虑硬件对地址的要求。",
        "source": "S17:p.15-16"
    },
    {
        "id": "Q109",
        "chapter": "ch04",
        "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-02",
        "type": "single",
        "tag": "core",
        "stem": "R1 的初值为 0x59，其余高位为 0。按课件例 1，分别把高、低半字节变为数字字符 ASCII 码，再将前者左移 8 位与后者相加，低 16 位为多少？",
        "options": [
            "0x3935",
            "0x3539",
            "0x0509",
            "0x5959"
        ],
        "answer": 1,
        "explanation": "高半字节是 5，低半字节是 9。分别与 0x30 按位或，得到字符编码 0x35 和 0x39。前者移到高字节后，0x3500+0x39=0x3539。\n题目问的是寄存器中的数值。若以后将这个半字以小端存进内存，按地址递增才会先看到 39、再看到 35。",
        "source": "S17:p.27 · S01:p.25,30 · S136[00:42:18]"
    },
    {
        "id": "Q110", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-01", "type": "single", "tag": "core",
        "stem": "语句 <code>Datastruc SPACE 280</code> 执行汇编后的效果是（ ）。",
        "options": [
            "分配 280 个 32 位字并填入 0xFF",
            "分配连续 280 个字节的存储单元并全部初始化为 0",
            "将标号 Datastruc 设为常量 280",
            "按 280 字节边界对齐"
        ],
        "answer": 1,
        "explanation": "SPACE（同义 %）按字节数分配一片连续内存并初始化为 0。\n若首地址记作 A，最后一个字节就在 A+279，下一可用位置为 A+280。不能因为处理器是 32 位就把 280 再乘 4。",
        "source": "S17:p.19"
    },
    {
        "id": "Q111", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-01", "type": "single", "tag": "core",
        "stem": "用 <code>Msg DCB \"Hi\", 0</code> 定义字符串后，若要显式把后续位置补齐到 4 字节边界，可使用哪条指示命令？",
        "options": ["END", "ALIGN", "ENTRY", "AREA"],
        "answer": 1,
        "explanation": "ALIGN 可填充至指定边界。例如从字对齐地址开始存入 H、i 和结束符共 3 字节，执行 ALIGN 4 会再补 1 字节。\n补齐字节用于满足后续对象的地址要求。字符串的终止符已经由 DCB 中的 0 给出，不能依赖对齐时碰巧补入的零。",
        "source": "S17:p.26-27 · S136[00:33:09]"
    },
    {
        "id": "Q112",
        "chapter": "ch04",
        "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-02",
        "type": "single",
        "tag": "core",
        "stem": "在课件的 BCD 转换例程中，存完结果后出现 <code>Here B Here</code>，后面还有数据定义和 END。正常执行到这里且没有异常时会怎样？",
        "options": [
            "遇到 END 自动退出程序",
            "处理器依次执行下面的数据定义",
            "反复跳回 Here，程序停留在该分支",
            "像执行 BX LR 一样返回调用者"
        ],
        "answer": 2,
        "explanation": "Here 标记的就是这条无条件分支，它把目标设为自身，所以下一条执行的仍是同一条分支。\nEND 只告诉汇编器源文件到此结束。它不会让 CPU 停机，DCB、DCD 等数据也不会因为跟在 END 附近就自动被跳过。",
        "source": "S17:p.26-28 · S13:p.39 · S136[00:53:42]"
    },
    {
        "id": "Q113", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-01", "type": "single", "tag": "core",
        "stem": "在多文件汇编工程中，<code>main.s</code> 要调用 <code>sub.s</code> 中定义的子程序 <code>SubFun</code>，两个文件中分别应使用哪个伪指令声明？（ ）",
        "options": [
            "main.s 用 EXPORT，sub.s 用 IMPORT",
            "main.s 用 IMPORT，sub.s 用 EXPORT",
            "两者都用 GLOBAL",
            "main.s 用 GET，sub.s 用 END"
        ],
        "answer": 1,
        "explanation": "main.s 通过 IMPORT SubFun 引用外部符号，sub.s 用 EXPORT SubFun 导出符号，实际入口标号也要写成 SubFun，避免声明和定义不一致。\n按符号所在位置判断方向，定义方把名字提供给外部，引用方声明需要这个名字。两边拼写不一致仍会导致链接失败。",
        "source": "S17:p.26,45 · S05:p.4-5"
    },
    {
        "id": "Q114", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-01", "type": "single", "tag": "core",
        "stem": "在 ARM 汇编源程序中，用于定义一个代码/数据段、声明程序入口点以及标记源文件结束的指示命令依次是（ ）。",
        "options": [
            "AREA、ENTRY、END",
            "SECTION、START、EXIT",
            "SEGMENT、MAIN、STOP",
            "ORG、ENTRY、RET"
        ],
        "answer": 0,
        "explanation": "经典汇编程序骨架：AREA MAIN, CODE, READONLY → ENTRY → 代码主体 → END。\nENTRY 和 END 描述的是源程序组织。实际运行到最后一条指令后，CPU 不会因为源文件中有 END 就自行停机。",
        "source": "S17:p.26-29"
    },
    {
        "id": "Q115",
        "chapter": "ch04",
        "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-01",
        "type": "single",
        "tag": "core",
        "stem": "例 2 要用 STR 把比较结果写入 Result。工程按段属性把可写数据段放到 RAM。要让 <code>Result DCD 0</code> 位于独立的可写数据段，前面应使用哪条声明？",
        "options": [
            "AREA SAVER, DATA, READWRITE",
            "AREA SAVER, DATA, READONLY",
            "AREA SAVER, CODE, READONLY",
            "EXPORT Result"
        ],
        "answer": 0,
        "explanation": "AREA 声明一个段。SAVER 是段名，DATA 指出这是数据段，READWRITE 要求它具备读写属性。课件用这一组合为运行时写入的 Result 留出空间。\nDCD 0 负责定义一个初值为零的字。仅把符号导出不会改变段的读写属性，只读数据段也不适合作为 STR 的目的地。",
        "source": "S17:p.26-29"
    },
    {
        "id": "Q116", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-01", "type": "single", "tag": "core",
        "stem": "在课件所举的 STM32F4 主 Flash 启动示例中，主 Flash 起始地址 <code>0x08000000</code> 映射到哪个地址，供处理器复位时读取向量表？",
        "options": ["0x20000000", "0x00000000", "0x40000000", "0xE000E000"],
        "answer": 1,
        "explanation": "该示例中，主 Flash 的起始内容也可从 0x00000000 访问。内核从向量表前两个字取得初始 MSP 和复位入口。其他系列的启动地址配置须按具体型号判断。\n复位时内核从启动映射区取初始栈和入口。映射地址可与 Flash 自身的物理地址不同，不代表芯片存放了两份相同程序。",
        "source": "S17:p.31-33 · S14:p.43"
    },
    {
        "id": "Q117", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-01", "type": "single", "tag": "core",
        "stem": "按课件的 STM32F4 示例，选择启动模式并控制存储器重映射时，硬件方式依赖（ ），软件方式修改（ ）寄存器的最低 2 位 <code>MEM_MODE</code>。",
        "options": [
            "BOOT1 和 BOOT0 引脚；SYSCFG_MEMRMP",
            "TX 和 RX 引脚；USART_BRR",
            "SWD 和 JTAG 引脚；NVIC_ISER",
            "SDA 和 SCL 引脚；SCB_VTOR"
        ],
        "answer": 0,
        "explanation": "硬件由 BOOT1/BOOT0 引脚配置启动模式；软件通过 SYSCFG_MEMRMP[1:0] MEM_MODE 配置重映射。\n先分清上电时由硬件选择的启动来源，与程序运行后通过配置改变的地址映射。重映射也不会把原存储器内容搬到新芯片。",
        "source": "S17:p.33-34"
    },
    {
        "id": "Q118", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-01", "type": "single", "tag": "core",
        "stem": "在课件所示的典型片内 Flash 启动布局中，RO（只读代码和常量）、RW（已初始化读写数据）和 ZI（零初始化数据）的运行地址通常分别位于（ ）。",
        "options": [
            "RO、RW、ZI 全部在 RAM",
            "RO 在 Flash，RW 和 ZI 在 RAM",
            "RO 和 RW 在 RAM，ZI 在 Flash",
            "全部在 CPU 内部寄存器"
        ],
        "answer": 1,
        "explanation": "按课件的典型片内 Flash 启动布局，RO 保留在 Flash 中。RW 的初值从 Flash 复制到 RAM，ZI 在 RAM 中清零，不必在加载映像里逐字保存这些零。\n判断某个变量归哪类，可先看运行时是否允许修改，再看是否需要保存非零初值。可修改且初值为零通常归入 ZI。",
        "source": "S17:p.42-43"
    },
    {
        "id": "Q119", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-02", "type": "single", "tag": "trap",
        "stem": "【条件码陷阱】执行 <code>CMP R0, R1</code> 后，判断“<strong>无符号数</strong> R0 > R1”和“<strong>有符号数</strong> R0 > R1”分别使用哪两个条件码？（ ）",
        "options": ["HI 和 GT", "GT 和 HI", "CS 和 GE", "LT 和 LO"],
        "answer": 0,
        "explanation": "无符号用 H/L：HI(>)、HS/CS(>=)、LO/CC(<)、LS(<=)；有符号用 G/L：GT(>)、GE(>=)、LT(<)、LE(<=)。\n无符号大于同时要求无借位且不相等。有符号大于要求 Z=0 且 N=V，必须把有符号溢出对结果符号的影响算进去。",
        "source": "S12:p.7 · S05:p.5"
    },
    {
        "id": "Q120", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-02", "type": "single", "tag": "trap",
        "stem": "设 <code>R0 = 0xFFFFFFFF</code>、<code>R1 = 1</code>。在两个独立片段中，<code>CMP R0, R1</code> 后分别接 <code>BHI Label1</code> 或 <code>BGT Label2</code>。哪种判断正确？",
        "options": [
            "两个都跳转",
            "BHI 跳转（无符号 4294967295 > 1），BGT 不跳转（有符号 -1 < 1）",
            "BHI 不跳转，BGT 跳转",
            "两个都不跳转"
        ],
        "answer": 1,
        "explanation": "CMP 得到 0xFFFFFFFE，C=1、Z=0、N=1、V=0。无符号比较 4294967295 大于 1，HI 成立。有符号比较 −1 小于 1，GT 不成立。\n同一组比特能解释成不同的整数。题目只执行了一次比较，两个分支从这次比较留下的不同标志组合中读出不同结论。",
        "source": "S12:p.7"
    },
    {
        "id": "Q121", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-02", "type": "single", "tag": "core",
        "stem": "在课件 S17:p.28 的 <code>GETMAX</code> 例程中：<code>CMP R1, R2</code> → <code>BHI Done</code> → <code>MOV R1, R2</code> → <code>Done:</code>，这段汇编实现的功能是（无符号数）（ ）。",
        "options": [
            "求 R1 与 R2 的最小值放入 R1",
            "求 R1 与 R2 的最大值放入 R1",
            "交换 R1 与 R2",
            "求 R1 - R2 的绝对值"
        ],
        "answer": 1,
        "explanation": "若 R1 无符号大于 R2，BHI 跳转并保留 R1。若 R1 小于或等于 R2，就把 R2 复制到 R1。两种情况下 R1 都是较大值或相等值。\n分两条路径走，跳转时保留 R1，不跳转时用 R2 覆盖 R1。两者相等时即使发生覆盖，最后的最大值仍然正确。",
        "source": "S17:p.28"
    },
    {
        "id": "Q122", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-02", "type": "single", "tag": "core",
        "stem": "已从压缩 BCD 中取出一个数字放入 R3，R3 的值在 0 至 9 之间。按课件例程，哪条指令可把它变成对应的 ASCII 码？",
        "options": [
            "ORR R3, R3, #0x30",
            "BIC R3, R3, #0x30",
            "LSL R3, R3, #4",
            "AND R3, R3, #0x0F"
        ],
        "answer": 0,
        "explanation": "数字字符 0 到 9 的 ASCII 码为 0x30 到 0x39。数字本身仅占低四位，与 0x30 按位或即可得到对应的字符编码。\n十进制数字 0 到 9 的编码低四位正好等于数字本身，高四位统一为 3。例如 7 与 0x30 按位或得到字符 7 的编码 0x37。",
        "source": "S17:p.27 · S134[01:30:06]"
    },
    {
        "id": "Q123", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-03", "type": "single", "tag": "core",
        "stem": "按基本 AAPCS 约定，普通 C 函数接收 4 个 32 位整型参数、返回 32 位整数。参数依次由哪些寄存器传入？",
        "options": ["R4–R7", "R0–R3", "R8–R11", "MSP 堆栈"],
        "answer": 1,
        "explanation": "四个单字整数参数依次由 R0、R1、R2、R3 传入，单字整数返回值由 R0 传回。宽参数或其他调用约定需另行分析。\n这是普通整型参数的基本传递方式。参数继续增加时，后续项进入栈，不能想当然地顺次用 R4、R5 接收。",
        "source": "S17:p.46 · S138[00:04:16]"
    },
    {
        "id": "Q124", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-03", "type": "single", "tag": "core",
        "stem": "按课件的六参数示例，普通函数 <code>int f(int x1, int x2, int x3, int x4, int x5, int x6)</code> 的每个 int 均为 32 位。刚进入函数、尚未改动 SP 时，x5 和 x6 位于何处？",
        "options": [
            "分别在 R4 和 R5",
            "x5 在 [SP]，x6 在 [SP,#4]",
            "x6 在 [SP]，x5 在 [SP,#4]",
            "不能传递超过 4 个参数"
        ],
        "answer": 1,
        "explanation": "前四个参数由 R0 至 R3 传递。按课件示意，先压 x6 再压 x5，满递减栈使 x5 位于 [SP]，x6 位于 [SP,#4]。实际代码也可先预留空间再写入，关键是入口布局。\n若函数刚进来又压入两个字，旧 SP 相对新 SP 高 8 字节，原本位于入口栈顶的 x5 就要改从当前 SP+8 读取。",
        "source": "S17:p.46,48"
    },
    {
        "id": "Q125",
        "chapter": "ch04",
        "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-03",
        "type": "single",
        "tag": "core",
        "stem": "调用者把循环次数存在 R2，子函数无参数并返回一个 int。调用结束后仍需用原计数和新返回值，哪种处理符合课件调用约定？",
        "options": [
            "调用前另存 R2，返回后恢复 R2，并从 R0 读取结果",
            "子函数无参数，R2 必定保持不变",
            "先还原调用前的 R0，再从 R0 取得新结果",
            "把计数放进 LR，再直接 BL 调用子函数"
        ],
        "answer": 0,
        "explanation": "即使没有实参，子函数也可以改写 R0 至 R3。调用前应把仍有用的 R2 存到不会被这次调用破坏的位置，返回后再恢复。\n整数返回值在 R0。若把调用之前保存的 R0 直接覆盖回来，就可能丢失结果。BL 本身还会更新 LR。",
        "source": "S17:p.46-48 · S13:p.39"
    },
    {
        "id": "Q126", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-03", "type": "judge", "tag": "core",
        "stem": "某子程序仅在 LR 中保留了外层返回地址，稍后还要返回外层。执行另一条 <code>BL</code> 进行嵌套调用前，必须先保存好原返回地址。",
        "options": ["正确", "错误"],
        "answer": 0,
        "explanation": "内层 BL 会覆盖 LR。常用 PUSH 保存原 LR，返回时可用 POP 恢复到 PC。也可用其他符合调用约定且能跨调用保留该值的方式。\n外层调用和内层调用各有一个返回点，单个 LR 不能同时保存两个值。先保护外层链接，待内层返回后再恢复即可。",
        "source": "S17:p.37-38 · S13:p.39"
    },
    {
        "id": "Q127", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-04", "type": "single", "tag": "core",
        "stem": "R0 指向以零字节结尾的 ASCII 字符串。哪组指令能读当前字节、让 R0 前进 1 字节，并判断读到的是否为结束符？",
        "options": [
            "LDR R2, [R0], #4 配合 CMP R2, #0",
            "LDRB R2, [R0], #1 配合 CMP R2, #0",
            "STRB R2, [R0], #1 配合 CMP R2, #0",
            "PUSH {R0}"
        ],
        "answer": 1,
        "explanation": "LDRB 按字节读取，后索引 #1 使 R0 加 1。CMP R2, #0 使结束符对应 Z=1，可接 BEQ 跳出循环。\n字节读取能精确判断每个字符是否为零。若改为一次读一个字再与零比较，只要同一字中还有其他非零字符就可能漏掉结束符。",
        "source": "S05:p.5 · S13:p.10,13"
    },
    {
        "id": "Q128", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-04", "type": "single", "tag": "core",
        "stem": "已知 R1 保存 32 位状态寄存器 STAT 的地址 <code>0x40001000</code>，bit0=1 表示就绪。DATA 的地址为 <code>0x40001004</code>。哪段代码能等待就绪后读取一次 DATA 到 R0？",
        "options": [
            "Wait: LDR R2,[R1] → TST R2,#1 → BEQ Wait → LDR R0,[R1,#4]",
            "Wait: LDR R2,[R1] → TST R2,#1 → BNE Wait → LDR R0,[R1,#4]",
            "Wait: STR R2,[R1] → CMP R2,#1 → BEQ Wait",
            "LDR R0, =0x40001004 → BX LR"
        ],
        "answer": 0,
        "explanation": "TST 只测试 bit0。未就绪时按位与的结果为 0，Z=1，BEQ 跳回 Wait。就绪时继续执行，从 R1+4 读取一个字到 R0。\n要让等待分支回到重新读取状态的位置。若只反复测试已经读入的寄存器副本，硬件后来就绪也不会反映到副本中。",
        "source": "S05:p.5 · S13:p.13,38 · S12:p.7"
    },
    {
        "id": "Q129", "chapter": "ch04", "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-03", "type": "single", "tag": "core",
        "stem": "在 CMSIS-CORE 标准软件架构中，负责提供<strong>复位处理程序与异常向量表</strong>的文件，以及负责<strong>时钟和总线基本配置</strong>的文件分别是（ ）。",
        "options": [
            "Startup_&lt;device&gt;.s 和 System_&lt;device&gt;.c",
            "System_&lt;device&gt;.c 和 Startup_&lt;device&gt;.s",
            "main.c 和 readme.txt",
            "stm32h7xx.h 和 linker.sct"
        ],
        "answer": 0,
        "explanation": "Startup_&lt;device&gt;.s 为启动汇编文件（向量表、Reset_Handler）；System_&lt;device&gt;.c 提供 SystemInit 时钟与总线配置。\n若复位后无法进入正确入口，先检查向量表和启动代码。若已经进入程序但时钟频率异常，再核对系统初始化设置。",
        "source": "S17:p.52-53"
    },
    {
        "id": "Q130",
        "chapter": "ch04",
        "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-03",
        "type": "judge",
        "tag": "core",
        "stem": "在课程的 C 调用汇编示例中，汇编叶函数可以用 <code>EXPORT</code> 导出函数名，入口用 <code>PUSH {R4-R7, LR}</code> 保存现场，返回前若 SP 仍指向该次压栈后的栈顶，就可用 <code>POP {R4-R7, PC}</code> 恢复并返回。",
        "options": [
            "正确",
            "错误"
        ],
        "answer": 0,
        "explanation": "EXPORT 让链接器能解析外部引用。此例压入和弹出各 5 个字，恢复 R4–R7，并把保存的返回地址装入 PC。若函数还要调用其他函数，应另外检查调用边界的栈对齐。\n数清栈上的五个字共占 20 字节。若还分配了局部变量，应在 POP 之前释放，让当前 SP 再次对准第一个保存项。",
        "source": "S17:p.38,45,49 · S13:p.23-27"
    },

    # 课堂与实验练习
    {
        "id": "Q273",
        "chapter": "ch04",
        "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-01",
        "type": "single",
        "tag": "core",
        "stem": "从地址 0x1000 依次执行数据定义 <code>DCB 1,2,3</code>、按 4 字节边界 ALIGN、<code>Value DCD 7</code>。Value 地址及两段数据间的填充量为多少？",
        "options": [
            "0x1008，5 字节",
            "0x1004，4 字节",
            "0x1003，0 字节",
            "0x1004，1 字节"
        ],
        "answer": 3,
        "explanation": "三个字节占用 0x1000 至 0x1002，下一可用地址为 0x1003。向上取到 4 的整数倍是 0x1004，只需要跳过一个字节。对齐参数指定的是边界，不代表每次固定插入同样多的字节。",
        "source": "S17:p.14-16,26 · S136[00:33:09]"
    },
    {
        "id": "Q274",
        "chapter": "ch04",
        "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-01",
        "type": "judge",
        "tag": "trap",
        "stem": "汇编时用 <code>WHILE … WEND</code> 将一个指令片段展开 4 次。展开由汇编器完成，无须为 WHILE 本身分配运行时计数寄存器。",
        "options": [
            "正确",
            "错误"
        ],
        "answer": 0,
        "explanation": "这是汇编控制命令，条件由汇编器在生成目标代码时判断。若展开四次，处理器实际看到四份相应代码，WHILE 本身不产生运行时计数器。用 SUBS 和 BNE 写出的运行时循环才需要运行时状态。",
        "source": "S17:p.20-22"
    },
    {
        "id": "Q275",
        "chapter": "ch04",
        "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-01",
        "type": "single",
        "tag": "core",
        "stem": "在课件的 Flash 启动布局中，一个以非零常数初始化、运行期间可改写的全局变量，为什么既占用 Flash 中的初值空间，又占用 RAM？",
        "options": [
            "它属于 ZI，必须把每个零都烧入 Flash",
            "所有变量始终同时写两份",
            "初值随映像保存，启动时复制到 RAM 供读写",
            "变量属于只读代码，运行时不能改"
        ],
        "answer": 2,
        "explanation": "分清加载地址和运行地址。RW 的初始内容断电后要能保留，随映像放在 Flash 中。启动代码按布局把它复制到 RAM，后续写操作作用于 RAM。ZI 只需要启动时清零，不需要等长的初值镜像。",
        "source": "S17:p.40-44"
    },
    {
        "id": "Q276",
        "chapter": "ch04",
        "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-02",
        "type": "single",
        "tag": "trap",
        "stem": "32 位计数器 R2 初值可为 0。循环先访问元素，再 <code>SUBS R2,R2,#1</code>、<code>BNE Loop</code>。要保证空数组不被读取，应怎样改？",
        "options": [
            "进入循环体前先比较 R2 与 0，相等则跳到出口",
            "把 SUBS 改为不更新标志的 SUB",
            "只在第一次读完后比较长度",
            "把 BNE 改为 BEQ"
        ],
        "answer": 0,
        "explanation": "问题出在第一次访存发生得太早。R2 初值为零时，尾部减一还会回绕到 0xFFFFFFFF，继续读出界数据。入口先判空可避免这次访问，原来的尾部递减判断仍可处理长度为正的数组。",
        "source": "S17:p.27-29 · S12:p.7 · 同学详解 §21"
    },
    {
        "id": "Q277",
        "chapter": "ch04",
        "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-02",
        "type": "single",
        "tag": "core",
        "stem": "对任意非空有符号 32 位数组求最大值，可能全负也可能正负混合。比较固定为 <code>CMP 新元素,当前最大值</code>，应选择哪种策略？",
        "options": [
            "初值为 0，按 BGT 更新",
            "初值为 0，按 BHI 更新",
            "用首元素初始化，后续按有符号大于时更新",
            "初值为首元素，按无符号 BHI 更新即可覆盖正负混合"
        ],
        "answer": 2,
        "explanation": "用第一个实际元素初始化，再按有符号大于 BGT 更新。若输入为 −9、−4、−8，结果是 −4，初值设为 0 则会返回一个数组里没有的值。\n若用无符号 BHI 处理 −1 和 2，0xFFFFFFFF 会被当作很大的正数。把数组限制为全负反而看不出这个错误。",
        "source": "S17:p.28-29 · S12:p.7 · 同学详解 §21"
    },
    {
        "id": "Q278",
        "chapter": "ch04",
        "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-03",
        "type": "single",
        "tag": "trap",
        "stem": "按基本 AAPCS，六个参数均为 32 位 int。被调函数入口即 <code>PUSH {R4-R6,LR}</code>，无其他栈操作。现在应从哪里读第六个参数？",
        "options": [
            "[SP,#24]",
            "[SP,#16]",
            "[SP,#20]",
            "[SP,#4]"
        ],
        "answer": 2,
        "explanation": "入口时第五个参数在旧 SP 处，第六个在旧 SP+4。四个寄存器占 16 字节，压栈后新 SP=旧 SP−16，因此第六个参数地址等于新 SP+20。偏移 16 指向第五个参数，偏移 4 则落在保存区内。",
        "source": "S17:p.38,46-48 · S136[01:27:27] · 同学详解 §20"
    },
    {
        "id": "Q279",
        "chapter": "ch04",
        "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-03",
        "type": "single",
        "tag": "core",
        "stem": "按基本 AAPCS，函数入口执行 <code>PUSH {R4,LR}</code>，随后在 R4 算出 32 位整数结果。SP 仍指向原保存区，哪段收尾能正确返回该值并恢复现场？",
        "options": [
            "MOV R0,R4 再 POP {R4,PC}",
            "POP {R4,PC} 再 MOV R0,R4",
            "只执行 BX LR",
            "MOV R4,R0 再 POP {R4,PC}"
        ],
        "answer": 0,
        "explanation": "调用者从 R0 取得单个整型返回值，所以要在恢复 R4 之前先把计算结果复制到 R0。随后 POP 取回调用者的 R4，并把保存的 LR 装入 PC。若先弹入 PC，后面的 MOV 不再顺序执行。",
        "source": "S17:p.38,46-49 · 同学详解 §20"
    },
    {
        "id": "Q280",
        "chapter": "ch04",
        "chapter_name": "第4章 ARM 汇编语言程序设计",
        "kp_id": "ch04-04",
        "type": "single",
        "tag": "trap",
        "stem": "指针从字符串首址开始。循环每次用 <code>LDRB R2,[R0],#1</code> 读字节，遇到零就退出。若第一个字节就是零，退出时 R0 与原首址之差和字符串长度分别是多少？",
        "options": [
            "1 和 1",
            "1 和 0",
            "0 和 0",
            "4 和 0"
        ],
        "answer": 1,
        "explanation": "后变址在读完字节后立即推进指针，读到结束符也会推进一次。空串没有可见字符，长度为零，但指针已越过终止字节。若用退出指针减首址求长度，需要再减去终止符占用的一个字节。",
        "source": "S01:p.25-26 · S13:p.10,13 · S17:p.14 · S05:p.5"
    },
]

assert 0xFFFFFFFF > 1  # 无符号
assert -1 < 1  # 有符号

# 计算验算
assert all((x | 0x30) == ord(str(x)) for x in range(10))
assert 0x40001000 + 4 == 0x40001004

# 计算验算
assert (0x1000+3+3)&~3==0x1004 and 0x1004-0x1003==1
assert (0-1)&0xffffffff == 0xffffffff
assert 4*4+4==20
assert bytes([0]).index(0)==0

# 计算验算
assert len("Hi".encode("ascii"))==2 and [7,9,11][4//4]==9
assert 5*4==20 and 20>>2==5
assert (((0x59>>4)|0x30)<<8) + ((0x59&15)|0x30)==0x3539

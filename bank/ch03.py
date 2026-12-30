# -*- coding: utf-8 -*-
"""第3章 ARM 指令系统 （54 题，Q059-Q102、Q263-Q272） — 全覆盖各类指令用法、寻址、移位、位域、堆栈与伪指令"""

QUESTIONS = [
    # --- 3.1 UAL、编码后缀、条件码、立即数 ---
    {
        "id": "Q059", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-01", "type": "single", "tag": "core",
        "stem": "在 ARM 统一汇编语言（UAL）中，书写 Thumb-2 指令时若需要显式强制使用 32 位或 16 位编码，应分别添加什么后缀？（ ）",
        "options": [
            ".32 和 .16",
            ".W 和 .N",
            ".L 和 .S",
            ".A 和 .T"
        ],
        "answer": 1,
        "explanation": ".W（Wide）指定 32 位代码格式，.N（Narrow）指定 16 位代码格式；注意 .N 不能把原本只能用 32 位编码的指令强行压缩成 16 位。\n先检查操作码、寄存器和立即数是否有相应编码，再看后缀要求。宽窄后缀选择指令占几字节，不改变被加载数据的宽度。",
        "source": "S12:p.3-4"
    },
    {
        "id": "Q060",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-01",
        "type": "judge",
        "tag": "core",
        "stem": "在 Cortex-M4 上依次执行 <code>MOVT R6,#0x8765</code>、<code>MOVW R6,#0x1234</code>，不论 R6 初值如何，结果都是 0x87651234。",
        "options": [
            "正确",
            "错误"
        ],
        "answer": 1,
        "explanation": "MOVT 将 0x8765 写入高半字，保留原低半字。随后 MOVW 装入 0x1234 时会将高半字清零，故结果是 0x00001234。\n要拼出 0x87651234，先用 MOVW 装低 16 位，再用 MOVT 补高 16 位。MOVW 中的 W 是指令名的一部分，和 .W 编码后缀所表达的含义不同。",
        "source": "S13:p.4-5,49 · S12:p.4"
    },
    {
        "id": "Q061", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-01", "type": "single", "tag": "core",
        "stem": "按课件的语法记号，尖括号 <code>&lt; &gt;</code>、花括号 <code>{ }</code> 和支持可选后缀的算术指令中的 <code>S</code> 分别表示什么？",
        "options": [
            "必填项、可选项、影响 APSR 标志位",
            "可选项、必填项、有符号运算",
            "立即数、寄存器、堆栈操作",
            "注释、标号、16 位编码"
        ],
        "answer": 0,
        "explanation": "尖括号表示必填，花括号表示可选。S 表示更新相应条件标志。例如 ADDS 可更新 N、Z、C、V，其他指令实际更新的标志由指令定义。\n要把课件的语法描述和实际代码分开。PUSH {R4,LR} 里的花括号是寄存器列表语法，不能按可选标记随便去掉。",
        "source": "S12:p.5-6 · S13:p.5,38"
    },
    {
        "id": "Q062", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-01", "type": "single", "tag": "core",
        "stem": "按课程统一汇编语法，以下哪一组的所有指令在执行时都自带更新条件标志的功能，无需附加 S 后缀？",
        "options": ["MOV、ADD", "LDR、STR", "CMP、TST、CMN、TEQ", "B、BL、BX"],
        "answer": 2,
        "explanation": "比较和测试指令 CMP（减法）、CMN（加法）、TST（按位与）、TEQ（异或）只更新标志位，不写回目标寄存器。\nCMP 和 CMN 分别借助减法与加法，TST 和 TEQ 分别借助按位与和异或。共同点是保留判断需要的标志，不写普通结果。",
        "source": "S13:p.38"
    },
    {
        "id": "Q063",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-01",
        "type": "single",
        "tag": "core",
        "stem": "指令 <code>TST R1, #0x01</code> 用于检测 <code>R1</code> 的 bit0 是否为 1。若 <code>R1</code> 的 bit0 为 <code>0</code>，执行后 <code>Z</code> 标志位和紧跟的 <code>BEQ Wait</code> 如何表现？（ ）",
        "options": [
            "Z=1，执行跳转到 Wait",
            "Z=0，不跳转",
            "Z=1，不跳转",
            "Z=0，执行跳转到 Wait"
        ],
        "answer": 0,
        "explanation": "TST 做按位与：bit0=0 时结果为 0，故零标志 Z=1；BEQ 在 Z=1（Equal）时跳转，回到 Wait。若本例规定 bit0=1 表示就绪，这就构成了等待逻辑。\n只观察最低位。偶数与 1 相与为零，奇数与 1 相与为一。测试没有破坏 R1，循环回去后仍要重新获取可能变化的数据。",
        "source": "S13:p.38 · S12:p.7 · S05:p.5"
    },
    {
        "id": "Q064", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-01", "type": "single", "tag": "core",
        "stem": "在 Thumb-2 中，依次执行 <code>CMP R0, R1</code>、<code>ITE HI</code>、<code>ADDHI R0, R0, #1</code> 和 <code>ADDLS R1, R1, #1</code>。把 R0、R1 看作无符号数，等价的 C 语句是（ ）。",
        "options": [
            "if (R0 > R1) R0++; else R1++;",
            "if (R0 < R1) R0++; else R1++;",
            "if (R0 == R1) R0++; else R1++;",
            "if (R0 >= R1) R0++; else R1++;"
        ],
        "answer": 0,
        "explanation": "CMP 比较两个数。HI 要求 C=1 且 Z=0，对应无符号大于。ITE 的第二条指令采用相反条件 LS，包含相等情形。因此只在 R0 大于 R1 时递增 R0，否则递增 R1。\n用相等值试一次能排除把大于误写成大于等于的选项。两数相等时 Z=1，执行的是后一条带 LS 的加法。",
        "source": "S12:p.7-8"
    },
    {
        "id": "Q065", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-01", "type": "single", "tag": "core",
        "stem": "在 Cortex-M4 上，只允许用一条 <code>MOV.W Rd, #imm</code>（Thumb 修改立即数）或 <code>MOVW Rd, #imm16</code> 装入常数。下列哪个常数无法这样装入？",
        "options": ["0xFF", "0x101", "0x32003200", "0x10002"],
        "answer": 3,
        "explanation": "0xFF 和 0x101 均可用 MOVW，其中 0x101 不能按 8 位旋转立即数编码。0x32003200 属于重复字节模式。0x10002 超过 16 位，其两个非零字节不同，又不能由一个 8 位有效值旋转生成。\n做这种题要给每个候选数两次机会，先看是否放得进无符号 16 位，再查复制或旋转模式。超出 65535 本身不能证明装不下。",
        "source": "S12:p.10,12 · S13:p.4-5"
    },

    # --- 3.2 八种基本寻址方式 ---
    {
        "id": "Q066",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-02",
        "type": "single",
        "tag": "trap",
        "stem": "R1 中保存的是一个可读表项的地址，表项中才是有效的 Thumb 目标指针。要从该表项得到目标并直接跳转，不生成新的返回链接，应选哪条指令？",
        "options": [
            "BX R1",
            "BLX R1",
            "LDR PC,[R1]",
            "MOV PC,R1"
        ],
        "answer": 2,
        "explanation": "R1 指向表项，必须先用方括号取出该地址里的一个字。将读出的有效指针装入 PC 即转到目标，LR 不会自动保存新链接。\nBX R1 会把 R1 自身当作目标指针。BLX R1 还会改写 LR。MOV PC,R1 也没有访问表项。",
        "source": "S12:p.22 · S13:p.39-40"
    },
    {
        "id": "Q067", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-02", "type": "single", "tag": "trap",
        "stem": "【术语辨析】指令 <code>LDRB R2, [R0], #1</code> 的寻址方式及执行顺序是（ ）。",
        "options": [
            "前变址自动索引：先 R0+=1，再读 [R0] 存入 R2",
            "基址加变址（后变址）：先读 [R0] 的 1 字节存入 R2，再自动 R0+=1",
            "寄存器间接寻址：只读 [R0] 到 R2，R0 不变",
            "多寄存器寻址：将 R0、R2 同时自增 1"
        ],
        "answer": 1,
        "explanation": "偏移量 #1 在方括号外。先读取 R0 所指的一字节，零扩展后写入 R2，再把 R0 加 1。\n方括号外的偏移在访存之后才使用。即使读出的是零字节，R0 仍加一，后续扫描字符串时要计入这个变化。",
        "source": "S12:p.23 · S13:p.10,13"
    },
    {
        "id": "Q068", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-02", "type": "single", "tag": "trap",
        "stem": "【术语辨析】指令 <code>ADD R0, R1, #5</code> 中源操作数 <code>#5</code> 和 <code>R1</code> 分别属于什么寻址方式？（ ）",
        "options": [
            "立即寻址、寄存器直接寻址",
            "寄存器间接寻址、立即寻址",
            "相对寻址、基址变址寻址",
            "堆栈寻址、立即寻址"
        ],
        "answer": 0,
        "explanation": "带 # 的常数是“立即寻址”；直接写寄存器名是“寄存器直接寻址”。\n区分源数来自哪里。带 # 的数已写进指令，寄存器名表示取寄存器内容参与运算。只有再把寄存器值当地址，才是间接寻址。",
        "source": "S12:p.19-20 · S132[00:36:58]"
    },
    {
        "id": "Q069", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-02", "type": "single", "tag": "core",
        "stem": "执行 <code>ADD R1, R1, R1, LSL #3</code> 前 R1 = 5。执行后 R1 的值是（ ）。",
        "options": [
            "R1 = 5 × 4 = 20",
            "R1 = 5 + 5 × 8 = 45（即 9 × R1）",
            "R1 = 5 × 8 = 40",
            "R1 = 5 + 3 = 8"
        ],
        "answer": 1,
        "explanation": "移位使用原 R1 的值，5 左移 3 位得 40，再加原值 5 得 45。移位步骤本身不改写源寄存器，最终加法结果写回 R1。\n同一条指令两处读取 R1 都使用执行前的旧值。先算第二个源项 5 左移三位为 40，再与原值 5 相加。",
        "source": "S12:p.14,16,21 · S132[00:30:09]"
    },
    {
        "id": "Q070",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-02",
        "type": "single",
        "tag": "core",
        "stem": "指令 <code>LDR R0, [R1, #4]!</code> 执行后（设原 <code>R1 = 0x2000</code>），访存地址和执行后 <code>R1</code> 的值分别是（ ）。",
        "options": [
            "访存 0x2000，R1 = 0x2004",
            "访存 0x2004，R1 = 0x2000",
            "访存 0x2004，R1 = 0x2004",
            "访存 0x2000，R1 = 0x2000"
        ],
        "answer": 2,
        "explanation": "前索引先用旧 R1 加 4 算出有效地址 0x2004。LDR 从该处读一个字，感叹号要求正常完成后把这个地址写回 R1。\n去掉感叹号仍读 0x2004，但 R1 保持 0x2000。若写成 [R1],#4，则有效地址才是 0x2000。",
        "source": "S13:p.13"
    },
    {
        "id": "Q071", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-02", "type": "single", "tag": "core",
        "stem": "指令 <code>STR R1, [R2, #0x04]</code>（无 <code>!</code>，设原 <code>R2 = 0x40000000</code>）执行后，数据写入地址和 <code>R2</code> 的新值分别是（ ）。",
        "options": [
            "写入 0x40000004，R2 仍为 0x40000000",
            "写入 0x40000004，R2 变为 0x40000004",
            "写入 0x40000000，R2 变为 0x40000004",
            "从 0x40000004 读出到 R1"
        ],
        "answer": 0,
        "explanation": "STR 写入的地址为 R2 + 4，即 0x40000004。方括号外没有 !，也没有后索引操作数，执行后 R2 保持原值。\n若把偏移移到右括号外，操作就变成先写旧地址再更新基址。区别不只在 R2 的最终值，还涉及究竟改了哪一个存储单元。",
        "source": "S13:p.13,15"
    },
    {
        "id": "Q072", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-02", "type": "single", "tag": "core",
        "stem": "以下关于四种堆栈方式的描述，“堆栈向<strong>低</strong>地址增长，且 SP 指向内含有效数据项的<strong>最低</strong>地址”对应的是（ ）。",
        "options": ["满递增（FA）", "空递增（EA）", "满递减（FD）", "空递减（ED）"],
        "answer": 2,
        "explanation": "满=SP 指向有效栈顶数据，空=SP 指向首个空单元；递增=向上生长，递减=向下生长。AAPCS 采用满递减 FD。\n“满”说明 SP 指着已占用的栈顶，“递减”说明再压入时朝低地址增长。两项定义合起来才决定先减后存。",
        "source": "S12:p.25-28 · S132[00:54:28]"
    },
    {
        "id": "Q073",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-02",
        "type": "judge",
        "tag": "trap",
        "stem": "按课件的寻址分类，分支指令用当前 PC 和指令中的有符号位移确定跳转地址，这种方式称为“寄存器间接寻址”。",
        "options": [
            "正确",
            "错误"
        ],
        "answer": 1,
        "explanation": "这种以 PC 为基准加位移得到目标的方式叫相对寻址。标号由汇编器或链接器换算成相对位置，指令无需把目标地址完整写进去。\n寄存器间接访存的典型形式是 LDR R0,[R1]，它把 R1 的内容作为读取数据的地址。",
        "source": "S12:p.18,22 · S13:p.39"
    },

    # --- 3.3 数据传送与单寄存器访存 ---
    {
        "id": "Q074", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-03", "type": "single", "tag": "core",
        "stem": "在 ARM Cortex-M 中，需要在<strong>普通通用寄存器</strong>与<strong>特殊功能寄存器</strong>（如 <code>APSR</code>、<code>CONTROL</code>、<code>PRIMASK</code>）之间传送数据时，必须使用哪组指令？（ ）",
        "options": ["MOV / MVN", "LDR / STR", "MRS / MSR", "LDM / STM"],
        "answer": 2,
        "explanation": "MRS 把允许读取的特殊寄存器值送入通用寄存器。MSR 把通用寄存器的值写入允许修改的特殊寄存器字段，写入效果还取决于权限。\n按数据流记忆，MRS 把特殊寄存器读入通用寄存器，MSR 则向特殊寄存器写入数据。还要另查当前权限是否允许这次写入。",
        "source": "S13:p.4-6"
    },
    {
        "id": "Q075", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-03", "type": "single", "tag": "core",
        "stem": "指令 <code>MVN R0, #0x00</code> 执行后，32 位寄存器 <code>R0</code> 的值为（ ）。",
        "options": ["0x00000000", "0xFFFFFFFF", "0x00000001", "0xFFFFFFFE"],
        "answer": 1,
        "explanation": "MVN（Move Not）先把源操作数按位取反再送入目标寄存器：~0x00000000 = 0xFFFFFFFF（常用来装入 -1）。\nMVN 对整个操作数按位取反。立即数写成两位十六进制零并不限制运算宽度，扩展到寄存器宽度后所有位都要反转。",
        "source": "S13:p.4-5"
    },
    {
        "id": "Q076", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-04", "type": "single", "tag": "core",
        "stem": "已知内存地址 <code>0x2000</code> 处存有 1 字节 <code>0xFE</code>。分别执行 <code>LDRB R0, [R1]</code> 和 <code>LDRSB R2, [R1]</code>（<code>R1=0x2000</code>）后，<code>R0</code> 和 <code>R2</code> 的值分别是（ ）。",
        "options": [
            "0x000000FE，0xFFFFFFFE",
            "0xFFFFFFFE，0x000000FE",
            "0x000000FE，0x000000FE",
            "0xFFFFFFFE，0xFFFFFFFE"
        ],
        "answer": 0,
        "explanation": "LDRB 加载无符号字节，高位零扩展（0x000000FE）；LDRSB 加载有符号字节，高位按符号位扩展（0xFE 最高位是 1 → 0xFFFFFFFE）。半字同理区分 LDRH/LDRSH。\n同一个字节的最低八位完全一样，差异只在扩展出来的 24 位。检查 bit7 为 1 时有没有向高位复制，就能区分两条指令。",
        "source": "S13:p.10,33"
    },
    {
        "id": "Q077", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-04", "type": "single", "tag": "core",
        "stem": "在 Cortex-M4 的加载和存储指令中，后缀 H、B、D 分别对应哪种传送宽度？",
        "options": [
            "半字（16位）、字节（8位）、双字（64位）",
            "高位、字节、双倍",
            "十六进制、二进制、十进制",
            "字（32位）、半字（16位）、字节（8位）"
        ],
        "answer": 0,
        "explanation": "LDRH/STRH 传送 16 位，LDRB/STRB 传送 8 位，LDRD/STRD 用两个 32 位寄存器传送 64 位。无这些宽度后缀的 LDR/STR 通常传送一个 32 位字。\n按数组类型反推最直观。字节数组每项 1 字节，半字数组每项 2 字节，双字每项 8 字节。传送宽度并不会自动替你选好地址步长。",
        "source": "S13:p.8,10"
    },

    # --- 3.4 多寄存器存取与满递减堆栈 ---
    {
        "id": "Q078",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-04",
        "type": "single",
        "tag": "core",
        "stem": "设原基址为 B，连续传送 n 个 32 位字。LDM/STM 的 IA 与 DB 两种模式所覆盖的字首地址范围分别是什么？",
        "options": [
            "B+4 至 B+4n，B−4(n−1) 至 B",
            "B 至 B+4(n−1)，B−4n 至 B−4",
            "B 至 B+4n，B−4n 至 B",
            "B−4n 至 B−4，B 至 B+4(n−1)"
        ],
        "answer": 1,
        "explanation": "IA 包含原基址，向高地址覆盖 n 个字。DB 先向下留出 n 个字的空间，最高的字在 B−4。两种情况下低编号寄存器均对应低地址。\n例如传 3 个字，IA 的偏移为 0、4、8，DB 为 −12、−8、−4。若要求写回，最终基址分别为 B+12、B−12。",
        "source": "S13:p.18,23"
    },
    {
        "id": "Q079", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-04", "type": "single", "tag": "trap",
        "stem": "【核心等价】在 ARM 满递减（FD）堆栈下，压栈指令 <code>PUSH {R0-R7, LR}</code> 和出栈指令 <code>POP {R0-R7, PC}</code> 分别完全等价于（ ）。",
        "options": [
            "STMIA SP!, {R0-R7, LR} 和 LDMDB SP!, {R0-R7, PC}",
            "STMDB SP!, {R0-R7, LR} 和 LDMIA SP!, {R0-R7, PC}",
            "STMDB SP, {R0-R7, LR} 和 LDMIA SP, {R0-R7, PC}",
            "STR R0, [SP] 和 LDR PC, [SP]"
        ],
        "answer": 1,
        "explanation": "两组指令都传送 9 个字。压栈用 STMDB SP!，从原 SP 减 36 字节处开始存储。出栈用 LDMIA SP!，从当前 SP 开始读取，再将 SP 加 36。\n写回符号不可忽略。若只完成数据传送却不修改 SP，后续栈操作就会以错误的栈顶为起点。",
        "source": "S13:p.24-27 · S134[00:14:05]"
    },
    {
        "id": "Q080", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-04", "type": "single", "tag": "core",
        "stem": "比较 Cortex-M4 的多寄存器传送与压栈、出栈操作，下列哪一项<strong>错误</strong>？",
        "options": [
            "STM/LDM 可用 R0 等寄存器提供基址，PUSH/POP 隐含使用 SP",
            "满递减栈上，PUSH 使 SP 减小，POP 使 SP 增大",
            "PUSH/POP 会按传送的字数更新 SP",
            "PUSH/POP 允许任意指定通用寄存器作为栈基址"
        ],
        "answer": 3,
        "explanation": "PUSH 和 POP 隐含使用 SP，分别减小和增大 SP。STM/LDM 可用其他允许的基址寄存器。不能为 PUSH 或 POP 任意指定基址。\n判断错误选项时，把两类指令分别展开。普通批量传送写明基址，PUSH 和 POP 已把栈基址选定，列表只是待传的寄存器。",
        "source": "S13:p.23-28"
    },
    {
        "id": "Q081", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-04", "type": "single", "tag": "core",
        "stem": "设 R8 = 0x2000 且目标区域可写。执行 <code>STMIA R8!, {R0-R3}</code> 时，哪个寄存器的值存入 0x2000？执行后 R8 变为多少？",
        "options": [
            "R3 存于 0x2000，R8 = 0x2010",
            "R0 存于 0x2000，R8 = 0x2010",
            "R0 存于 0x2000，R8 = 0x200C",
            "R3 存于 0x2000，R8 = 0x2000"
        ],
        "answer": 1,
        "explanation": "低编号寄存器对应低地址。R0 写入起始地址 0x2000，四个字共 16 字节，回写后 R8 = 0x2010。\n本次共传四个字。最后一个字从 0x200C 开始，占用至 0x200F，因此写回到下一个空闲位置 0x2010。",
        "source": "S13:p.18,23"
    },
    {
        "id": "Q082",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-04",
        "type": "single",
        "tag": "core",
        "stem": "沿用课件的抽象地址，假设栈区可写且空间足够。满递减栈 SP 初值为 0x4020，执行 <code>PUSH {R0-R7,LR}</code> 后，SP 和地址 0x401C 存放的寄存器分别是（ ）。",
        "options": [
            "SP = 0x3FFC，0x401C 存 LR",
            "SP = 0x3FFC，0x401C 存 R0",
            "SP = 0x4044，0x401C 存 LR",
            "SP = 0x4000，0x401C 存 R7"
        ],
        "answer": 0,
        "explanation": "9 个寄存器 × 4 = 36 = 0x24。SP = 0x4020 - 0x24 = 0x3FFC；大编号 LR 落在 SP_old - 4 = 0x401C。\n先把 R0 至 R7 按编号排好，再把 LR 放在最高地址。末字占 0x401C 至 0x401F，刚好止于原栈顶之前。",
        "source": "S13:p.23-25 · S05:p.4"
    },
    {
        "id": "Q083", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-04", "type": "single", "tag": "trap",
        "stem": "【边界陷阱】设 LR 含合法的 Thumb 返回地址，原 <code>SP = 0x20001000</code>，依次执行 <code>PUSH {R0-R2, LR}</code> 和 <code>POP {R4-R6, PC}</code> 后，<code>SP</code> 的值为（ ）。",
        "options": [
            "0x20000FF0",
            "0x20001000",
            "0x20001010",
            "等于被弹出寄存器 R6 的值"
        ],
        "answer": 1,
        "explanation": "PUSH 传送 4 个字，SP 减 0x10 到 0x20000FF0。POP 也传送 4 个字，SP 加 0x10 恢复到 0x20001000。\n弹出时按地址由低到高装入 R4、R5、R6、PC。列表名称可以改变，决定 SP 恢复量的是弹出的字数。",
        "source": "S13:p.24-27"
    },
    {
        "id": "Q084",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-04",
        "type": "single",
        "tag": "trap",
        "stem": "普通子程序入口执行 <code>PUSH {R4-R6,LR}</code>，原 LR 含合法返回地址。结束时 SP 已回到保存区起点，保存内容未改。执行 <code>POP {R4-R6,PC}</code> 有何效果？",
        "options": [
            "仅恢复 R4-R6，还需另写 BX LR",
            "恢复 R4-R6 的同时把原 LR 弹出给 PC，直接完成子程序返回",
            "把 PC 的值保存到 LR",
            "会导致 SP 偏移 4 字节"
        ],
        "answer": 1,
        "explanation": "入栈存 LR、出栈弹到 PC，一步完成“恢复现场 + 恢复 SP + 返回调用点”。\nPC 得到的是先前压入的 LR 所含返回信息。若改为弹回 LR，通常还要另写 BX LR 才能真正改变控制流。",
        "source": "S13:p.26-27,39"
    },

    # --- 3.5 算术、逻辑、比较与移位循环指令 ---
    {
        "id": "Q085",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-03",
        "type": "single",
        "tag": "core",
        "stem": "使用 Thumb-2 统一汇编语法，在 IT 块外计算 R1:R0 与 R3:R2 之和，低 64 位放入 R5:R4，冒号左侧是高字。初始 C 未知，哪组指令对所有输入都正确？",
        "options": [
            "ADD R4, R0, R2 → ADD R5, R1, R3",
            "ADDS R4, R0, R2 → ADC R5, R1, R3",
            "ADD R4, R0, R2 → ADC R5, R1, R3",
            "ADDS R4, R0, R2 → SBC R5, R1, R3"
        ],
        "answer": 1,
        "explanation": "低字用 ADDS 更新 C，高字用 ADC 将低字进位加到 R1 + R3 中。普通 ADD 不保证生成所需的新进位。\n用低字 0xFFFFFFFF 加 1 检查最有效。低字回到零，高字必须额外加 1。若低字没有更新 C，高字加法就可能误用旧进位。",
        "source": "S13:p.29-30 · S12:p.5"
    },
    {
        "id": "Q086", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-03", "type": "single", "tag": "core",
        "stem": "ARM 逆向减法指令 <code>RSB R0, R1, #0</code> 执行的等价运算是（ ）。",
        "options": [
            "R0 = R1 - 0",
            "R0 = 0 - R1（求 R1 的相反数）",
            "R0 = R1 + 1",
            "R0 = ~R1"
        ],
        "answer": 1,
        "explanation": "RSB（Reverse Subtract）= 第二操作数减去第一操作数，因为立即数只能放在第二操作数位置，所以 RSB R0, R1, #0 是求负数的标准写法。\n把普通 SUB 的被减数和减数交换即可理解 RSB。若 R1=5，结果是 −5 的补码。最低负数取负时还需注意定长溢出。",
        "source": "S13:p.30"
    },
    {
        "id": "Q087", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-03", "type": "single", "tag": "core",
        "stem": "要将 <code>R0</code> 的bit2（从 bit0 开始编号）（掩码 <code>0x04</code>）<strong>置 1</strong>，以及将其<strong>清 0</strong>（均不影响其他位），应分别使用（ ）。",
        "options": [
            "ORR R0, R0, #0x04 和 BIC R0, R0, #0x04",
            "AND R0, R0, #0x04 和 ORR R0, R0, #0x04",
            "BIC R0, R0, #0x04 和 EOR R0, R0, #0x04",
            "EOR R0, R0, #0x04 和 AND R0, R0, #0x04"
        ],
        "answer": 0,
        "explanation": "掩码 0x04 只有 bit2 为 1。ORR 对应位置 1，BIC 将该位清 0，其他位保持不变。AND 0x04 则会把其他位全部清零。\n从 bit0 起编号，bit2 对应 1 左移两位。ORR 把掩码为 1 的位强置 1，BIC 将这些位强清零，异或则会翻转。",
        "source": "S13:p.31"
    },
    {
        "id": "Q088", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-03", "type": "single", "tag": "core",
        "stem": "在课件汇编例程（S17:p.29）中，指令 <code>EOR R1, R1, R1</code> 起到的作用是（ ）。",
        "options": [
            "将 R1 按位取反",
            "将 R1 清零（等价 MOV R1, #0）",
            "将 R1 全部置 1",
            "把 R1 加 1"
        ],
        "answer": 1,
        "explanation": "任何数与自身按位异或（EOR）结果恒为 0。\n逐位看，同一位的两份输入只可能是 0 与 0 或 1 与 1，异或结果都为 0。因此无需知道进入例程前 R1 的初始值。",
        "source": "S17:p.29 · S13:p.31"
    },
    {
        "id": "Q089", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-03", "type": "single", "tag": "core",
        "stem": "乘累加指令 <code>MLA R0, R1, R2, R3</code> 执行的操作是（ ）。",
        "options": [
            "R0 = (R1 + R2) × R3",
            "R0 = R1 × R2 + R3",
            "R0 = R1 × R3 + R2",
            "R0 = R1 + R2 + R3"
        ],
        "answer": 1,
        "explanation": "MLA 计算乘积再加累加项，结果写入目标寄存器。这里 R0 取 R1 × R2 + R3 的低 32 位。\n代入 R1=2、R2=3、R3=4，结果是 2×3+4=10。加数是最后一个源寄存器，不默认读取原目标寄存器。",
        "source": "S13:p.30"
    },
    {
        "id": "Q090", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-03", "type": "single", "tag": "trap",
        "stem": "ARM 没有直接的循环左移指令 <code>ROL</code>。要把 <code>R0</code> 中的 32 位值<strong>循环左移 8 位</strong>并存回 <code>R0</code>，应写为（ ）。",
        "options": [
            "LSL R0, R0, #8",
            "ROR R0, R0, #8",
            "ROR R0, R0, #24",
            "ASR R0, R0, #24"
        ],
        "answer": 2,
        "explanation": "32 位数据循环左移 n 位等价于循环右移 (32-n) 位：32 - 8 = 24，故写 ROR R0, R0, #24。\n在 32 位环上，向左走 8 格与向右走 24 格落在同一位置。普通左移会丢弃高八位，无法让它们回到低端。",
        "source": "S12:p.14-15 · S13:p.32 · S05:p.4"
    },
    {
        "id": "Q091",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-03",
        "type": "single",
        "tag": "core",
        "stem": "两次独立试验都从 R0 = 0xFFFFFFF0 开始。分别对该值执行 LSR #2 与 ASR #2，所得的两个 32 位结果依次为（ ）。",
        "options": [
            "0x3FFFFFFC、0xFFFFFFFC",
            "0xFFFFFFFC、0x3FFFFFFC",
            "0x3FFFFFFC、0x3FFFFFFC",
            "0xFFFFFFFC、0xFFFFFFFC"
        ],
        "answer": 0,
        "explanation": "LSR 从高位补零，得到 0x3FFFFFFC。ASR 复制原符号位，本例高位补 1，结果为 0xFFFFFFFC，即 −4。一般而言，算术右移的除法解释是向负无穷取整。\n两条指令移出的低位相同，只是高位补入的内容不同。原最高位为零时两者结果可能完全相同。",
        "source": "S12:p.15 · S13:p.32 · S132[00:31:49]"
    },
    {
        "id": "Q092",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-03",
        "type": "single",
        "tag": "core",
        "stem": "在 IT 块外执行 <code>RRXS R0,R1</code> 前，R1=0x00000002，C=1。执行后的 R0 和 C 依次是什么？",
        "options": [
            "0x00000001，0",
            "0x80000001，0",
            "0x80000001，1",
            "0x00000001，1"
        ],
        "answer": 1,
        "explanation": "R1 右移一位得到 1，旧 C=1 补入结果 bit31，故 R0=0x80000001。原 R1 的 bit0 是 0，带 S 的形式将它写回 C。\n若省去 S，仍会读入原 C，但不更新进位标志。如果换成普通循环右移，补入最高位的则是移出的最低位。",
        "source": "S13:p.32 · S12:p.15 · S134[00:43:30]"
    },

    # --- 3.6 符号扩展、位域处理、字节调序 ---
    {
        "id": "Q093", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-03", "type": "single", "tag": "core",
        "stem": "课件 S13:p.36 例题：已知 <code>R0 = 0x1234FFFF</code>，执行位域清零指令 <code>BFC R0, #4, #10</code> 后，<code>R0</code> 的值变为（ ）。",
        "options": ["0x1234C00F", "0x1234FC0F", "0x1234000F", "0x1234FF00"],
        "answer": 0,
        "explanation": "BFC Rd, #lsb, #width：从第 lsb 位开始清零连续 width 位。从 bit4 起清 10 位（即 bit4~bit13），掩码为 0x00003FF0，0x1234FFFF & ~0x3FF0 = 0x1234C00F。\n从 bit4 开始清十位，最后一位是 bit13。最低四位和 bit15、bit14 都保留，所以低半字以 C 开头、以 F 结尾。",
        "source": "S13:p.35-36"
    },
    {
        "id": "Q094", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-03", "type": "single", "tag": "core",
        "stem": "课件 S13:p.36 例题：已知 <code>R0 = 0x12345678</code>，<code>R1 = 0xAABBCCDD</code>，执行位域插入指令 <code>BFI R1, R0, #8, #16</code> 后，<code>R1</code> 的值为（ ）。",
        "options": ["0xAA5678DD", "0x5678CCDD", "0xAABB5678", "0x1234CCDD"],
        "answer": 0,
        "explanation": "BFI Rd, Rn, #lsb, #width：把 Rn 的最低 width 位插入到 Rd 从 lsb 位开始的位域。把 R0 低 16 位(0x5678)插到 R1 的 bit8~bit23，替换掉 BBCC，得 0xAA5678DD。\n先把目标按字节写成 AA、BB、CC、DD。中间两字节用源的低半字替换，头尾保持原样，源寄存器本身不改变。",
        "source": "S13:p.35-36"
    },
    {
        "id": "Q095", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-03", "type": "single", "tag": "core",
        "stem": "指令 <code>RBIT R0, R1</code> 的功能是（ ）。",
        "options": [
            "将 R1 按字节（8 位）反转顺序（大小端转换）",
            "将 R1 的 32 个二进制位完全前后倒序（bit0↔bit31, bit1↔bit30…）",
            "将 R1 算术右移 1 位",
            "统计 R1 中前导零的个数"
        ],
        "answer": 1,
        "explanation": "RBIT 反转 32 位字中的【位顺序】（如 0xB4E10C23 → 0xC430872D）；而 REV 反转的是【字节顺序】（用于大小端转换）。\n用仅 bit0 为 1 的输入检验，RBIT 将它移到 bit31，得到 0x80000000。若只是反转字节，最高的 1 只会到 bit24。",
        "source": "S13:p.35,37"
    },
    {
        "id": "Q096", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-03", "type": "single", "tag": "core",
        "stem": "在 Cortex-M4 中，要把一个 32 位字的四个字节逆序排列，例如将 0x12345678 变为 0x78563412，应选哪条指令？",
        "options": ["RBIT", "REV", "BFC", "SXTB"],
        "answer": 1,
        "explanation": "REV（Byte-Reverse Word）专门按字节翻转 32 位字的端序；REV16 则分别翻转高/低两个半字内的字节。\n例如输入 0x11223344，REV 得 0x44332211。每一组两位十六进制数一起移动，组内各位的相对顺序保持不变。",
        "source": "S13:p.34,37"
    },

    # --- 3.7 跳转与伪指令 ---
    {
        "id": "Q097",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-03",
        "type": "single",
        "tag": "core",
        "stem": "寄存器 R3 已保存有效的 Thumb 函数指针。要求通过它间接调用函数，并让处理器自动保存返回链接。应选择哪条指令？",
        "options": [
            "BX R3",
            "MOV PC,R3",
            "BLX R3",
            "LDR PC,[R3]"
        ],
        "answer": 2,
        "explanation": "BLX R3 通过寄存器取得跳转目标，同时把调用返回链接写入 LR。函数指针的 bit0 应符合 Thumb 状态要求。\nBX R3 与 MOV PC,R3 不生成新链接。LDR PC,[R3] 又多作了一次访存，会把函数入口处的内容当成目标指针。",
        "source": "S13:p.39-40 · S14:p.23"
    },
    {
        "id": "Q098", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-03", "type": "single", "tag": "core",
        "stem": "在 Cortex-M4 上，关于使用 <code>BX LR</code> 返回，下列说法正确的是（ ）。",
        "options": [
            "BX LR 可同时清零 R0",
            "普通返回要求 LR 的 bit0 为 1，在异常处理模式还可用有效的 EXC_RETURN 触发异常返回",
            "MOV PC, LR 不能在 Cortex-M4 中运行",
            "BX LR 会自动把 SP 加 4"
        ],
        "answer": 1,
        "explanation": "普通子程序返回时，LR 应含带 Thumb 状态标记的返回地址。若处于异常处理模式且 LR 中为有效的 EXC_RETURN，则 BX LR 可触发异常返回。普通 BX LR 不会自动调整 SP。\n同一条 BX LR 的行为取决于 LR 当前存的内容和处理器模式。不能把异常返回码当成普通程序地址去取指。",
        "source": "S13:p.39-40 · S11:p.27"
    },
    {
        "id": "Q099", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-02", "type": "single", "tag": "trap",
        "stem": "【易混对比】语句 <code>LDR R0, =0x40001000</code> 与 <code>LDR R0, [R1]</code>（设 <code>R1=0x40001000</code>）的本质区别是（ ）。",
        "options": [
            "两者完全等价，都从 0x40001000 读取内存数据",
            "前者是伪指令，把立即数 0x40001000 装入 R0；后者访存，把地址 0x40001000 处的内容装入 R0",
            "前者把 R0 存入地址 0x40001000；后者相反",
            "前者把 0x40001000 赋值给助记符 LDR"
        ],
        "answer": 1,
        "explanation": "等号形式要求把常量本身装入 R0，汇编器可能使用立即数指令或从文字池取常量。方括号形式把 R1 当作数据地址，读取该地址处的字。\n判断是否需要第二次加载，先问目标是取得地址还是取得内容。若第一条只得到外设地址，还需用该地址作基址读取数据。",
        "source": "S13:p.13,46-48 · S05:p.2"
    },
    {
        "id": "Q100",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-02",
        "type": "single",
        "tag": "core",
        "stem": "按课件的文字池方案，汇编 <code>LDR R0, =0x12345678</code> 时，该常量无法用单条 MOV、MOVW 或 MVN 直接构造，且文字池可达。汇编器如何处理？",
        "options": [
            "把 0x12345678 作为有效地址读取该处的字",
            "把常量放进文字池，用 PC 相对的 LDR 读出它",
            "把文字池表项自身的地址赋给 R0",
            "把常量直接放入一条 MOVW 的 16 位立即数字段"
        ],
        "answer": 1,
        "explanation": "汇编器将常量放入可达的文字池，生成一条相对于 PC 寻址的 LDR 从池中读取常量。该伪指令要求把常量装入 R0，不是读取地址 0x12345678 中的数据。\n文字池是代码附近保存常量的区域。处理器执行真实加载指令时读出池中的数，得到的是常量本身，不是池的位置。",
        "source": "S13:p.46-48"
    },
    {
        "id": "Q101",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-02",
        "type": "single",
        "tag": "core",
        "stem": "在课件的地址读取示例中，标号 Delay 的地址为 0x6800。按该示例的汇编结果，<code>ADRL R0,Delay</code> 产生几条指令，R0 最终得到什么？",
        "options": [
            "一条，得到标号处存放的指令编码",
            "两条，得到地址 0x6800",
            "两条，得到标号处的第一个字",
            "一条，直接跳到 0x6800"
        ],
        "answer": 1,
        "explanation": "第 3 章下册第 45 页给出的反汇编用两条 ADD 累加偏移，结果为标号 Delay 的地址 0x6800。整个过程没有读取该标号处的指令字，也不改变执行位置。\n这里限定为课件的示例展开。不同指令集、汇编器和地址范围下，取地址的实际指令序列可能不同。",
        "source": "S13:p.42-45 · S134[01:13:24]"
    },
    {
        "id": "Q102", "chapter": "ch03", "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-02", "type": "single", "tag": "core",
        "stem": "在课程使用的 ARM 汇编器中，<code>MOV32 R3, #0xABCDEF12</code> 与 <code>NOP</code> 分别起什么作用？",
        "options": [
            "将常量 0xABCDEF12 装入 R3；执行空操作",
            "从内存 0xABCDEF12 读数据到 R3；触发软复位",
            "只装载高 16 位；关闭全局中断",
            "把 R3 清零；跳转到 0xABCDEF12"
        ],
        "answer": 0,
        "explanation": "MOV32 可展开为 MOVW 和 MOVT，分别设置低、高 16 位，组合为 0xABCDEF12。NOP 为空操作，可用于填充，不能据此保证精确延时。\n把常量分为高半字 ABCD 和低半字 EF12。高半字装入时必须保留先前设置的低半字，才能组合成原来的 32 位值。",
        "source": "S13:p.4-5,49-50"
    },

    # 课堂与实验练习
    {
        "id": "Q263",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-01",
        "type": "single",
        "tag": "trap",
        "stem": "R0=R1=7，R2=1。依次执行 <code>CMP R0,R1</code>、<code>ADDS R2,R2,#1</code>、<code>BEQ Same</code>。控制流怎样走？",
        "options": [
            "不跳转，BEQ 读到的是加法后的 Z=0",
            "跳转，CMP 已经置 Z",
            "不跳转，因为相等时 C 必为 0",
            "跳转，因为 R0 和 R1 没有改动"
        ],
        "answer": 0,
        "explanation": "CMP 先计算 7−7，Z 置 1。ADDS 随后算出 2 并更新标志，Z 又变成 0。BEQ 只检查执行到该处时的 Z，并不保存上一次比较的结果。若必须保留比较结论，可把分支紧接在 CMP 后面。",
        "source": "S12:p.5-7 · S13:p.29,38 · S134[00:46:43]"
    },
    {
        "id": "Q264",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-01",
        "type": "single",
        "tag": "core",
        "stem": "执行 <code>CMP R0,R1</code> 后 C=1、Z=1。按无符号数判断，以下哪对分支条件同时成立？",
        "options": [
            "BHI 与 BEQ",
            "BHS 与 BLS",
            "BLO 与 BNE",
            "BHI 与 BLO"
        ],
        "answer": 1,
        "explanation": "Z=1 表示两数相等，减法无借位使 C=1。HS 是大于等于，LS 是小于等于，相等值同时满足两者。HI 还需要 Z=0，LO 则需要 C=0。最容易丢分的是把包含等号的两个条件看成互斥。",
        "source": "S12:p.7 · S134[00:47:20]"
    },
    {
        "id": "Q265",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-02",
        "type": "single",
        "tag": "core",
        "stem": "R1 保存字数组首址 0x20001000，R2=3。执行 <code>LDR R5,[R1,R2,LSL #2]</code> 后，访存地址及 R2 分别是什么？",
        "options": [
            "0x20001008，3",
            "0x20001003，3",
            "0x2000100C，3",
            "0x2000100C，12"
        ],
        "answer": 2,
        "explanation": "每个字占 4 字节，所以第 3 号元素的字节偏移是 3 左移 2 位，即 12。基址加 0x0C 得有效地址。移位在形成地址的过程中临时完成，R2 没有被写回，R5 才是读取结果的目标。",
        "source": "S12:p.21-23 · S13:p.9-11 · 同学详解 §19"
    },
    {
        "id": "Q266",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-02",
        "type": "single",
        "tag": "trap",
        "stem": "R0 初值为 0x2000。先执行 <code>LDRH R1,[R0],#2</code>，再执行 <code>LDRB R2,[R0,#1]</code>。第二次读哪个字节，最终 R0 为多少？",
        "options": [
            "读 0x2003，R0=0x2003",
            "读 0x2001，R0=0x2000",
            "读 0x2004，R0=0x2004",
            "读 0x2003，R0=0x2002"
        ],
        "answer": 3,
        "explanation": "第一条后变址先在 0x2000 读半字，再令 R0 加 2。第二条以更新后的 0x2002 为基址，偏移 1 到 0x2003，但没有感叹号，不写回。把每条指令的有效地址与执行后基址分两列即可核对。",
        "source": "S13:p.8-15 · 同学详解 §19"
    },
    {
        "id": "Q267",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-03",
        "type": "single",
        "tag": "core",
        "stem": "要仅清除一个 32 位寄存器中的 bit11 至 bit8（含两端），<code>BFC R4,#8,#?</code> 应填多少？",
        "options": [
            "4",
            "3",
            "12",
            "11"
        ],
        "answer": 0,
        "explanation": "BFC 的两个立即数分别表示最低位编号和字段宽度。把 bit8、9、10、11 逐个列出共 4 位，也可算 11−8+1=4。填 11 会把宽度误当成最高位编号，连更高的位也会被清掉。",
        "source": "S13:p.36"
    },
    {
        "id": "Q268",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-03",
        "type": "single",
        "tag": "core",
        "stem": "把寄存器中的无符号数 0xABCD 的 bit7 至 bit4 提取出来，要求结果右对齐且其余位清零。哪组操作正确？",
        "options": [
            "先与 0xF0 相与，再左移 4 位",
            "先逻辑右移 4 位，再与 0x0F 按位相与",
            "先与 0x0F 相与，再右移 4 位",
            "只右移 4 位"
        ],
        "answer": 1,
        "explanation": "目标是十六进制数码 C。右移 4 位得到 0xABC，再与 0x0F 相与得到 0xC。只右移会残留更高位，先与 0x0F 相与则会在移位前把要取的字段抹掉。也可先用 0xF0 掩码保留原位置，再右移。",
        "source": "S12:p.14-16 · S13:p.31-32"
    },
    {
        "id": "Q269",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-04",
        "type": "judge",
        "tag": "trap",
        "stem": "小端内存从偶地址 A 起依次为 0x80、0x00。用 <code>LDRSH</code> 从 A 读半字会得到 +128，尽管首字节的 bit7 为 1。",
        "options": [
            "正确",
            "错误"
        ],
        "answer": 0,
        "explanation": "先按小端把两个字节组成半字 0x0080，再检查这个半字的 bit15，它为 0。符号扩展到 32 位后是 0x00000080，即 +128。若改用 LDRSB 只读首字节，才会把该字节的 bit7 当成符号位。",
        "source": "S13:p.7-10,33 · S01:p.30-32"
    },
    {
        "id": "Q270",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-04",
        "type": "single",
        "tag": "core",
        "stem": "R3=0x1234ABCD。先执行 <code>STRB R3,[R0,#1]</code>，原内存从 R0 起为 11、22、33、44（十六进制）。写后四字节依地址递增怎样排列？",
        "options": [
            "11 AB 33 44",
            "11 CD 33 44",
            "CD AB 34 12",
            "11 12 33 44"
        ],
        "answer": 1,
        "explanation": "STRB 只选源寄存器最低 8 位 0xCD。地址偏移 1 决定写到第二个字节，不会把寄存器也偏移到第二个字节。其余三个内存字节保持原值，字节写入本身没有多字节端序问题。",
        "source": "S13:p.8-15 · S01:p.30-32"
    },
    {
        "id": "Q271",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-04",
        "type": "single",
        "tag": "trap",
        "stem": "依次执行 <code>PUSH {R1,R5}</code> 和 <code>POP {R2,R3}</code>，中间无其他栈操作。已知原 R1=11、R5=55，执行后怎样？",
        "options": [
            "R2=11，R3=55，SP 减 8",
            "R2=55，R3=11，SP 恢复",
            "寄存器列表不同，无法弹栈",
            "R2=11，R3=55，SP 恢复"
        ],
        "answer": 3,
        "explanation": "一条多寄存器 PUSH 将低编号 R1 放在新 SP 所指的低地址，R5 放在其上方 4 字节。POP 同样把低地址交给低编号 R2，再把高地址交给 R3。两次传送各两个字，SP 先减 8 再加 8。",
        "source": "S13:p.23-28 · 同学详解 §20"
    },
    {
        "id": "Q272",
        "chapter": "ch03",
        "chapter_name": "第3章 ARM 指令系统",
        "kp_id": "ch03-04",
        "type": "judge",
        "tag": "core",
        "stem": "初始 SP 相同且空间足够。先单独 PUSH R1、再单独 PUSH R5，与一条 <code>PUSH {R1,R5}</code> 的最终 SP 和栈内容总是相同。",
        "options": [
            "正确",
            "错误"
        ],
        "answer": 1,
        "explanation": "两种写法都压入两个字，最终 SP 都减 8。分两次压栈时第二次继续向低地址扩展，最后低地址存 R5。合成一条时按寄存器编号排列，低地址存 R1。取 R1 和 R5 原值不同即可构成反例。",
        "source": "S13:p.23-28 · 同学详解 §20"
    },
]

# 数值断言验算
assert (0x1234FFFF & ~(((1 << 10) - 1) << 4)) == 0x1234C00F
assert ((0xAABBCCDD & ~(0xFFFF << 8)) | ((0x12345678 & 0xFFFF) << 8)) == 0xAA5678DD
assert int(f"{0xB4E10C23:032b}"[::-1], 2) == 0xC430872D
assert (0xFFFFFFF0 >> 2) == 0x3FFFFFFC
assert 0x4020 - 9 * 4 == 0x3FFC
assert 0x20001000 - 4 * 4 == 0x20000FF0

# 计算验算
# Q065 依 ThumbExpandImm 枚举字节重复模式和带隐式最高位的旋转模式
_mov_imm = {b * mul for mul in (1,0x00010001,0x01000100,0x01010101) for b in range(256)}
_mov_imm.update(((b >> n) | (b << (32-n))) & 0xffffffff for b in range(128,256) for n in range(8,32))
_q65 = next(q for q in QUESTIONS if q['id'] == 'Q065')
assert [x for x in _q65["options"] if int(x,16)>65535 and int(x,16) not in _mov_imm] == [_q65["options"][_q65["answer"]]]
assert (~0 & 0xffffffff)==0xffffffff and int.from_bytes(bytes([0xfe]),'big',signed=True) & 0xffffffff == 0xfffffffe
assert 5+(5<<3)==45 and 0x2000+4==0x2004 and 0x40000000+4==0x40000004
assert 0x2000+4*4==0x2010 and 0x4020-4==0x401C
assert 0x20000FF0 + 4*4 == 0x20001000
assert 1<<2 == 0x04 and 32-8==24
assert (-16 >> 2) & 0xffffffff == 0xfffffffc
assert int.from_bytes((0x12345678).to_bytes(4,'little'),'big')==0x78563412

# 计算验算
assert 7-7 == 0 and 1+1 != 0
assert 0x20001000+(3<<2)==0x2000100c
assert 0x2000+2==0x2002 and 0x2002+1==0x2003
assert 11-8+1==4 and ((0xabcd>>4)&15)==12
assert int.from_bytes(bytes([128,0]), "little", signed=True)==128
assert 0x1234abcd & 0xff == 0xcd
assert list(zip((2,3), (11,55)))==[(2,11),(3,55)] and -2*4 + 2*4 == 0
assert list(reversed([1,5])) != sorted([1,5])

# 计算验算
assert (0x87650000 | 0x1234) & 0xffff == 0x00001234
assert list(range(0,4*3,4))==[0,4,8] and list(range(-4*3,0,4))==[-12,-8,-4]
assert ((1<<31)|(2>>1),2&1)==(0x80000001,0)

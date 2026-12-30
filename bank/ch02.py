# -*- coding: utf-8 -*-
"""第2章 ARM Cortex-M 微处理器 （38 题，Q029-Q058、Q255-Q262）"""

QUESTIONS = [
    {
        "id": "Q029", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-01", "type": "single", "tag": "core",
        "stem": "ARM Cortex 三大产品系列中，面向手机/操作系统等高性能应用处理器、面向强实时安全控制、面向低功耗微控制器（MCU）的分别是（ ）。",
        "options": [
            "Cortex-M / Cortex-R / Cortex-A",
            "Cortex-A / Cortex-R / Cortex-M",
            "Cortex-R / Cortex-A / Cortex-M",
            "Cortex-A / Cortex-M / Cortex-R"
        ],
        "answer": 1,
        "explanation": "A 表示 Application，R 表示 Real-time，M 表示 Microcontroller。课程使用的 STM32F4 和 STM32H7 采用 Cortex-M 系列内核。\n分辨选项时可先锁定课程实验板的 M，再用高性能应用与实时控制区分 A 和 R。产品系列与具体芯片型号分属不同层次。",
        "source": "S14:p.6"
    },
    {
        "id": "Q030",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-01",
        "type": "single",
        "tag": "core",
        "stem": "按课程采用的 ARMv7 架构系列划分，Cortex-M4 和 Cortex-M7 属于哪个系列？",
        "options": [
            "ARMv4T",
            "ARMv5TE",
            "ARMv6",
            "ARMv7-M 系列（含 ARMv7E-M）"
        ],
        "answer": 3,
        "explanation": "课程把面向微控制器的 ARMv7 架构统称为 ARMv7-M。细分时，M4 和 M7 实现带 DSP 扩展的 ARMv7E-M，M3 实现基础的 ARMv7-M。\n题干若问具体扩展，注意字母 E 所代表的增强能力。若问 A、R、M 三个分支，则两种内核都归到微控制器一支。",
        "source": "S14:p.5-10 · S12:p.3"
    },
    {
        "id": "Q031",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-01",
        "type": "single",
        "tag": "core",
        "stem": "按课件的入门对照，经典 ARM 和早期 Thumb 的典型单条指令宽度各是多少？Cortex-M4 的 Thumb-2 支持哪些编码长度？",
        "options": [
            "32 位和 16 位；16 位和 32 位混合编码",
            "16 位和 32 位；纯 32 位编码",
            "32 位和 32 位；纯 16 位编码",
            "8 位和 16 位；16 位和 64 位混合编码"
        ],
        "answer": 0,
        "explanation": "课件以经典 ARM 的 32 位编码和早期 Thumb 常用的 16 位编码作对照。Thumb-2 在同一指令流中支持 16 位和 32 位编码。\n这里说的是指令占用的空间。即使操作的是 32 位寄存器，某条具体指令仍可采用 16 位编码。",
        "source": "S03:p.1 · S14:p.10 · S12:p.3"
    },
    {
        "id": "Q032",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-01",
        "type": "single",
        "tag": "core",
        "stem": "按课程所说的自然对齐规则，字节、半字和字的位宽及起始地址要求分别是什么？",
        "options": [
            "字节(8位)、半字(16位, 2字节对齐)、字(32位, 4字节对齐)",
            "半字节(4位)、字节(8位)、字(16位, 2字节对齐)",
            "字节(8位)、字(16位)、双字(32位, 4字节对齐)",
            "字节(8位)、字(32位, 2字节对齐)、长字(64位)"
        ],
        "answer": 0,
        "explanation": "字节为 8 位，可从任意字节地址开始。半字为 16 位，自然对齐地址是 2 的倍数。字为 32 位，自然对齐地址是 4 的倍数。题目只问自然对齐，不讨论某些指令支持的非对齐访问。\n看地址末两位最方便。0x1002 是偶数，所以半字自然对齐，但它不能被 4 整除，作为字地址时不满足自然对齐。",
        "source": "S01:p.28-31 · S03:p.1 · S13:p.7-10"
    },
    {
        "id": "Q033",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-02",
        "type": "single",
        "tag": "core",
        "stem": "在配置了可选保护部件的 Cortex-M4 上，系统希望禁止非特权任务写入某段 RAM，但允许特权代码写入。哪一部件直接用于设置这类区域访问权限？",
        "options": [
            "NVIC",
            "MPU",
            "SysTick",
            "DMA 控制器"
        ],
        "answer": 1,
        "explanation": "第 2 章将 MPU 列为可选的内存保护单元。题目要求按存储区域和访问等级限制读写，可由 MPU 的区域权限完成。\nCONTROL 决定线程的访问等级，区域规则要另行配置。分开使用 MSP 和 PSP 也不会自动形成访问保护。",
        "source": "S14:p.10,17,28 · S128[00:25:11]"
    },
    {
        "id": "Q034", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-01", "type": "judge", "tag": "core",
        "stem": "Cortex-M4 处理器既支持经典的 32 位 ARM 状态，也支持 16/32 位混合的 Thumb-2 状态。",
        "options": ["正确", "错误"],
        "answer": 1,
        "explanation": "Cortex-M4 在 Thumb 状态下可执行 16 位和 32 位编码的 Thumb 指令，不支持经典 ARM 状态。暂停执行时可进入调试状态。\n不要看到指令长度为 32 位就判断切换了状态。Thumb-2 的宽编码本身就占 32 位，仍属于 Thumb 指令。",
        "source": "S14:p.17-18"
    },
    {
        "id": "Q035",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-02",
        "type": "single",
        "tag": "core",
        "stem": "Cortex-M4 的“调试状态”通常是在什么情况下进入的？（ ）",
        "options": [
            "系统刚上电复位时",
            "发生普通定时器中断时",
            "已启用停机调试，命中使内核暂停的断点时",
            "在线程模式切换到非特权级时"
        ],
        "answer": 2,
        "explanation": "当断点等调试事件使内核暂停执行时，处理器进入调试状态。仅连接调试器、复位或发生普通中断都不等同于暂停。\n观察程序是否因调试事件停止执行。若只是进入中断服务程序，CPU 仍在取指执行，改变的是操作模式。",
        "source": "S14:p.17-18"
    },
    {
        "id": "Q036", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-02", "type": "single", "tag": "core",
        "stem": "关于 Cortex-M4 的线程模式（Thread）与处理模式（Handler），下列说法正确的是（ ）。",
        "options": [
            "Handler 模式可运行在非特权级",
            "Thread 模式只能运行在特权级",
            "Handler 模式恒为特权级且固定使用 MSP",
            "复位后处理器直接进入 Handler 模式"
        ],
        "answer": 2,
        "explanation": "复位后进入特权级 Thread 模式；执行异常/中断进入 Handler 模式（恒为特权级，强制使用 MSP）；只有 Thread 模式可切换到非特权级或选用 PSP。\n三个维度可以分别判断。运行普通程序时可选特权级和线程栈，进入处理模式后这两项则固定，指令仍在 Thumb 状态执行。",
        "source": "S14:p.19,21-22 · S128[00:42:46]"
    },
    {
        "id": "Q037", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-02", "type": "single", "tag": "trap",
        "stem": "【权限陷阱】当 Cortex-M4 的 Thread 模式处于<strong>非特权级</strong>时，软件想重新切回<strong>特权级</strong>，正确的方法是（ ）。",
        "options": [
            "直接写 CONTROL 寄存器最低位清零即可",
            "执行一条 NOP 指令",
            "触发异常/中断（如 SVC）进入 Handler 模式后，再在特权级下修改 CONTROL",
            "重新设置 R0 寄存器为 0"
        ],
        "answer": 2,
        "explanation": "非特权线程不能自行清除 CONTROL.nPRIV。可通过 SVC 进入特权处理模式，由服务程序按需清除该位，再异常返回到特权线程模式。\n单纯触发异常只让服务程序具备特权。若不调整返回线程的权限配置，异常返回后原线程仍可能处在非特权级。",
        "source": "S14:p.19,28"
    },
    {
        "id": "Q038",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-03",
        "type": "single",
        "tag": "core",
        "stem": "在 Cortex-M4 的 R0–R12 中，哪一组完整列出了低寄存器？",
        "options": [
            "R0–R3",
            "R0–R7",
            "R4–R11",
            "R8–R12"
        ],
        "answer": 1,
        "explanation": "R0–R7 为低寄存器，大多数 16 位指令和许多 32 位指令可访问；R8–R12 为高寄存器，主要由 32 位指令和少量 16 位指令访问。\n判断某条窄指令能否编码，要看它给寄存器编号留了几位。三位只能区分 8 个编号，对应 R0 至 R7。",
        "source": "S14:p.21"
    },
    {
        "id": "Q039", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-03", "type": "judge", "tag": "core",
        "stem": "Cortex-M4 处理器复位后，通用寄存器 <code>R0–R12</code> 的初始值全部被硬件自动清零。",
        "options": ["正确", "错误"],
        "answer": 1,
        "explanation": "课件将 R0～R12 的复位初值标为未定义。不能假设寄存器已经清零，程序应在读取前赋予所需的值。\n如果循环累加器未初始化，调试时偶然为零也不能保证下次启动仍为零。应在循环前明确赋零或装入初值。",
        "source": "S14:p.21"
    },
    {
        "id": "Q040", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-03", "type": "single", "tag": "core",
        "stem": "Cortex-M4 中，哪个逻辑寄存器在作为当前堆栈指针使用时，会映射到 MSP 或 PSP 之一？",
        "options": ["R12", "R13（SP）", "R14（LR）", "R15（PC）"],
        "answer": 1,
        "explanation": "R13 是堆栈指针 SP，物理上对应主堆栈指针 MSP（默认、Handler 模式必用）和进程堆栈指针 PSP（仅 Thread 模式可选）。\n程序写 PUSH 时隐含使用当前 SP。在已切到 PSP 的线程里，压栈改变 PSP，另一个栈指针的数值无需跟着改变。",
        "source": "S14:p.21-22"
    },
    {
        "id": "Q041",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-03",
        "type": "single",
        "tag": "core",
        "stem": "在嵌入式操作系统（RTOS）设计中，把 MSP 和 PSP 分开使用的核心好处是（ ）。",
        "options": [
            "自动阻止用户任务写入内核栈",
            "分别管理内核和用户任务的栈空间，降低相互干扰的风险",
            "让处理模式也能自由选择 PSP",
            "让每次异常进入都把全部现场只压入 MSP"
        ],
        "answer": 1,
        "explanation": "通常内核和异常处理程序使用 MSP，用户任务使用 PSP。分栈可降低干扰，但栈指针的分离本身不能阻止内存越界写入。\n想象一个任务在自己的栈上保存局部变量，内核另用一片空间处理异常。两块区域仍需规划边界，否则地址重叠仍会破坏数据。",
        "source": "S14:p.22,35-36 · S11:p.25"
    },
    {
        "id": "Q042",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-03",
        "type": "single",
        "tag": "trap",
        "stem": "普通子程序调用中，BL 将返回链接写入哪个寄存器？修改哪个寄存器可以直接改变接下来的执行位置？",
        "options": [
            "PC（R15）和 LR（R14）",
            "LR（R14）和 PC（R15）",
            "SP（R13）和 PC（R15）",
            "APSR 和 LR（R14）"
        ],
        "answer": 1,
        "explanation": "执行 BL 时，R14（LR）接收返回链接，R15（PC）转向子程序入口。用 BX LR 返回时，LR 再为跳转提供目标。\nPC 决定控制流。若问某条 Thumb 指令把 PC 当作源操作数读出多少，还要另看当前指令地址和该指令的对齐规则。",
        "source": "S14:p.23"
    },
    {
        "id": "Q043", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-03", "type": "judge", "tag": "trap",
        "stem": "【细节陷阱】当 Cortex-M4 响应异常进入中断服务程序时，<code>LR（R14）</code> 里存放的仍然是普通的“被中断指令下一条地址”。",
        "options": ["正确", "错误"],
        "answer": 1,
        "explanation": "刚进入异常处理程序时，硬件在 LR 中写入 EXC_RETURN，用于指示异常返回方式。恢复执行所需的 PC 值由异常栈帧提供。处理程序后续调用子程序时 LR 仍可能被改写。\n若在服务程序中还要执行 BL，必须保护原来的异常返回信息。否则子程序调用写入的新 LR 不能替代原有 EXC_RETURN。",
        "source": "S14:p.23 · S11:p.27"
    },
    {
        "id": "Q044",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-03",
        "type": "single",
        "tag": "core",
        "stem": "Cortex-M4 执行 <code>MOV R0,PC</code>，把 PC 作为普通源寄存器读取。R0 得到的值为（ ）。",
        "options": [
            "当前指令地址",
            "当前指令地址 + 2",
            "当前指令地址 + 4",
            "上一条指令地址"
        ],
        "answer": 2,
        "explanation": "按课件，普通读取 PC 得到当前指令起始地址加 4。例如该 MOV 位于 0x1002，则 R0 为 0x1006，与指令本身长 2 字节还是 4 字节无关。\n某些 PC 相对取常量指令还会将基址按字对齐。这里没有访存，也没有这一步对齐。",
        "source": "S14:p.23"
    },
    {
        "id": "Q045", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-03", "type": "single", "tag": "core",
        "stem": "32 位组合程序状态寄存器 <code>xPSR</code> 由哪三个部分组成？其中保存当前中断向量号的是（ ）。",
        "options": [
            "APSR / IPSR / EPSR，保存向量号的是 IPSR",
            "APSR / IPSR / EPSR，保存向量号的是 APSR",
            "CPSR / SPSR / APSR，保存向量号的是 SPSR",
            "APSR / CPSR / EPSR，保存向量号的是 EPSR"
        ],
        "answer": 0,
        "explanation": "APSR 保存运算标志 N/Z/C/V/Q；IPSR 保存当前异常/中断向量号（线程模式为 0）；EPSR 含 Thumb 状态位 T 与 ICI/IT 状态。\n可以按问题分类记忆。算术结果看 A，当前异常号看 I，执行状态看 E。把三者合起来才是完整的 xPSR。",
        "source": "S14:p.25-26"
    },
    {
        "id": "Q046", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-03", "type": "single", "tag": "core",
        "stem": "执行多周期指令（如 <code>LDM/STM</code>）途中如果被异常打断，<code>xPSR</code> 中哪一个子寄存器负责保存“可中断-可继续指令（ICI）和 IT 块状态”？其中的 T 位又表示什么？（ ）",
        "options": [
            "EPSR；T 位表示 Thumb 状态，正常执行时为 1",
            "IPSR；T 位表示 Thread 模式",
            "APSR；T 位表示是否发生溢出",
            "CONTROL；T 位表示特权级"
        ],
        "answer": 0,
        "explanation": "EPSR 保存执行状态，ICI 与 IT 状态共享部分位。Cortex-M4 正常执行 Thumb 指令时 T=1，T 不表示线程模式。\nICI 记录多次传送中需要恢复的进度，IT 保存条件执行信息。两者都是执行上下文，与记录进位的 APSR 作用不同。",
        "source": "S14:p.26"
    },
    {
        "id": "Q047", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-03", "type": "single", "tag": "trap",
        "stem": "【边界陷阱】按课堂的逻辑优先级号比较，所有有效位都用于抢占优先级。BASEPRI 对应的非零阈值为 3，优先级号为 0、2、3、5 的外部中断中，哪些会被它屏蔽？",
        "options": ["仅 5", "3 和 5", "0 和 2", "0、2、3"],
        "answer": 1,
        "explanation": "非零阈值屏蔽编号大于或等于阈值的中断。3 等于阈值，5 大于阈值，两者都被屏蔽。0 和 2 不受此限制。实际写寄存器须按实现的高位编码，不能把逻辑编号直接当作寄存器原始值。\n列出允许区间 0 到 2，再取其余编号即可。先把等号放入被屏蔽一侧，能避免在紧迫度和数值方向之间反复转换。",
        "source": "S14:p.27 · S11:p.16,18 · S130[00:22:50]"
    },
    {
        "id": "Q048",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-03",
        "type": "judge",
        "tag": "trap",
        "stem": "已实现 4 位优先级且全部用于抢占。仅将 BASEPRI 对应的非零逻辑门槛由 3 改为 5，会使更多普通 IRQ 受到 BASEPRI 屏蔽。",
        "options": [
            "正确",
            "错误"
        ],
        "answer": 1,
        "explanation": "原来优先级号 3、4、5 及更大者被屏蔽。改为 5 后，只屏蔽编号 5 及更大者。\n优先级号为 3 或 4 的请求从屏蔽范围移出，范围缩小。如果它们还被 PRIMASK 或相应通道的使能状态限制，也未必会立即响应。",
        "source": "S14:p.27 · S11:p.16,18 · S130[00:22:56]"
    },
    {
        "id": "Q049", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-03", "type": "single", "tag": "trap",
        "stem": "【边界陷阱】将 <code>BASEPRI</code> 设置为 <code>0</code> 时，其实际作用是（ ）。",
        "options": [
            "屏蔽包括 NMI 在内的所有中断",
            "屏蔽优先级号 ≥ 0 的所有外部中断",
            "BASEPRI 本身不屏蔽任何中断",
            "仅屏蔽优先级号为 0 的中断"
        ],
        "answer": 2,
        "explanation": "BASEPRI 为 0 时关闭其自身的优先级屏蔽功能。其他屏蔽寄存器和中断使能状态仍然有效。\n零是专门定义的关闭值，不能把它直接代入非零阈值的不等式，否则会错误推出屏蔽所有优先级。",
        "source": "S14:p.27"
    },
    {
        "id": "Q050", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-03", "type": "single", "tag": "trap",
        "stem": "不计复位，分别只将 PRIMASK 或 FAULTMASK 置 1，仍不受该寄存器屏蔽的异常有哪些？",
        "options": [
            "PRIMASK 放行 NMI 和 HardFault；FAULTMASK 仅放行 NMI",
            "PRIMASK 仅放行 NMI；FAULTMASK 放行 NMI 和 HardFault",
            "两者都会屏蔽 NMI 和 HardFault",
            "PRIMASK 与 FAULTMASK 在非特权级下也可随便修改"
        ],
        "answer": 0,
        "explanation": "PRIMASK 放行 NMI 与 HardFault；FAULTMASK 连 HardFault 也关，只剩 NMI；两者都只能在特权级下访问。\n若希望仍能接收 HardFault，就不能用更严格的 FAULTMASK。遇到最高紧迫度的普通 IRQ，也不能把它误归为 NMI。",
        "source": "S14:p.27 · S11:p.14-15"
    },
    {
        "id": "Q051", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-03", "type": "single", "tag": "core",
        "stem": "在 Cortex-M4 中，用来定义“线程模式的特权等级”以及“选择 MSP 还是 PSP”的特殊寄存器是（ ）。",
        "options": ["xPSR", "CONTROL", "PRIMASK", "BASEPRI"],
        "answer": 1,
        "explanation": "CONTROL 寄存器有两个作用：① 决定 Thread 模式的访问级别（特权/非特权）；② 选择 Thread 模式使用 MSP 还是 PSP。\n两种选择彼此独立。特权线程可以选 PSP，不能仅凭当前使用的是进程栈，就断定线程一定处于非特权级。",
        "source": "S14:p.28"
    },
    {
        "id": "Q052", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-04", "type": "single", "tag": "core",
        "stem": "在 Cortex-M4 的典型总线图中，从 Code 区取指、对 Code 区作数据访问、访问 SRAM 区，分别通过哪条总线？（ ）",
        "options": [
            "ICode 总线取指、DCode 总线读写数据、System 系统总线访问 SRAM",
            "System 总线取指、ICode 总线读写 SRAM、PPB 访问 Code 区",
            "AHB 取指、I2C 读数据、SPI 访问 SRAM",
            "全部共用一条总线"
        ],
        "answer": 0,
        "explanation": "Code 区内的取指走 ICode，数据访问走 DCode。SRAM 区及片上外设区通过 System 总线访问。具体区域是否可写还取决于存储器类型和权限。\n例如同一片 Flash 里既有指令又有常量表，按表地址加载常量属于数据访问。应同时看地址所在区域和访问用途。",
        "source": "S14:p.31"
    },
    {
        "id": "Q053",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-04",
        "type": "single",
        "tag": "core",
        "stem": "在实现位带功能的 Cortex-M4 系统中，向有效位带别名地址写入 0 或 1 来修改一位，硬件会执行哪种操作？",
        "options": [
            "把包含此位的整个字写为 0 或 1",
            "对原位带区域的目标位执行原子读改写",
            "只改别名区内一份独立副本",
            "必须由软件先读取原字，修改后再写回"
        ],
        "answer": 1,
        "explanation": "通过位带别名地址修改单个位，会被硬件自动转换为对位带区域的“读-修改-写”操作，方便原子位控制。\n普通软件若先读整个字、修改后再写回，期间其他执行流的更新可能被覆盖。别名访问把指定位更新交给硬件一次完成。",
        "source": "S14:p.10,31 · S128[00:25:15]"
    },
    {
        "id": "Q054", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-04", "type": "single", "tag": "core",
        "stem": "Cortex-M4 的 4GB 存储空间中，内置中断控制器 NVIC 和调试部件位于哪一区域的总线上？（ ）",
        "options": ["Code 代码区", "片上 SRAM 区", "私有外设总线（PPB）", "片外 RAM 区"],
        "answer": 2,
        "explanation": "PPB（私有外设总线）专门分配给内核内置部件，包括 NVIC、SysTick、SCB 及调试组件等。\n这些部件与内核紧密相连。看到“外设”二字还要区分是内核私有部件，还是 GPIO、串口等芯片外设。",
        "source": "S14:p.32"
    },
    {
        "id": "Q055", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-04", "type": "single", "tag": "core",
        "stem": "按课件对 Cortex-M4 复位范围的分类，既复位处理器和外设寄存器，又保留调试支持部件的是（ ）。",
        "options": ["上电复位", "系统复位", "处理器复位（内核复位）", "仅复位调试支持部件"],
        "answer": 1,
        "explanation": "范围从大到小：上电复位（全复位）> 系统复位（处理器+外设，不含调试部件）> 处理器/内核复位（仅处理器，保留外设状态）。\n从题目的保留项反推，保留调试部件可以排除全复位，而外设寄存器又被复位，说明范围比仅复位内核更大。",
        "source": "S14:p.41-42"
    },
    {
        "id": "Q056", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-04", "type": "single", "tag": "core",
        "stem": "Cortex-M4 复位时，若向量表基址为 0，地址 0x00000000 与 0x00000004 处的两个字分别用于初始化什么？复位向量 bit0 为 1 表示什么？",
        "options": [
            "依次装入 PC 和 MSP；LSB=1 表示特权级",
            "依次初始化 MSP 和 PC；bit0=1 表示 Thumb 状态",
            "依次装入 PSP 和 LR；LSB=1 表示小端模式",
            "依次装入 SP 和 LR；LSB=1 表示满递减栈"
        ],
        "answer": 1,
        "explanation": "第一个字是初始 MSP，第二个字是复位向量。向量 bit0 为 1 表示 Thumb 状态，实际取指的入口地址清除 bit0。例如向量为 0x101 时从 0x100 取指。\n先把表项地址、表项内容、实际执行地址分成三列。0x04 是读指针的位置，并不要求复位代码放在 0x04。",
        "source": "S14:p.43-44 · S130[01:30:12]"
    },
    {
        "id": "Q057", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-04", "type": "single", "tag": "trap",
        "stem": "【复位栈顶计算】已知 Cortex-M4 使用满递减栈，若分配给堆栈的 SRAM 区域为 <code>0x20007C00–0x20007FFF</code>（1 KB），要用足整个栈区，则向量表第 1 个字（初始 <code>MSP</code> 值）应设为（ ）。",
        "options": ["0x20007C00", "0x20007FFF", "0x20007FFC", "0x20008000"],
        "answer": 3,
        "explanation": "要使用全部 1 KB 栈空间，初始 MSP 取最高字节地址加 1，即 0x20008000。第一次压入一个字时，SP 先减 4 至 0x20007FFC，再存入该字。\n若误把 0x20007FFC 作为初始值，第一次压栈会落到 0x20007FF8，最高的一个字就被白白空出来了。",
        "source": "S14:p.44"
    },
    {
        "id": "Q058", "chapter": "ch02", "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-04", "type": "single", "tag": "core",
        "stem": "Cortex-M4 向量表中每个表项占多少字节？若复位处理程序从 0x100 开始执行，复位向量应填什么值？",
        "options": ["2 字节，0x100", "4 字节，0x101", "4 字节，0x100", "8 字节，0x102"],
        "answer": 1,
        "explanation": "每项为 32 位，即 4 字节。第 0 项存初始 MSP，第 1 项存复位向量。实际入口 0x100 加上 Thumb 状态标志位得到 0x101。\n入口地址是偶数，向量中把最低位置 1 后保存状态信息。取指时去掉该位，不能把实际第一条指令当作从奇地址开始。",
        "source": "S14:p.40,43-44 · S03:p.2 · S130[01:21:46]"
    },

    # 课堂与实验练习
    {
        "id": "Q255",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-01",
        "type": "single",
        "tag": "core",
        "stem": "从偶地址 0x08000100 开始顺序存放三条 Thumb-2 指令，长度依次为 16、32、16 位。第三条指令的首地址是多少？",
        "options": [
            "0x0800010C",
            "0x08000108",
            "0x08000104",
            "0x08000106"
        ],
        "answer": 3,
        "explanation": "先按字节换算前两条的长度，分别占 2 和 4 字节。第三条起点是首地址加 6，第二条可以从半字边界开始。不能统一按每条 4 字节计算，也不要把执行时读 PC 的加 4 规则混作指令长度。",
        "source": "S14:p.10,18 · S12:p.3-5"
    },
    {
        "id": "Q256",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-02",
        "type": "judge",
        "tag": "trap",
        "stem": "某同学看到函数名 Reset_Handler，便判断复位后执行第一条启动指令时一定处在 Handler 模式。",
        "options": [
            "正确",
            "错误"
        ],
        "answer": 1,
        "explanation": "复位是特殊入口，内核初始化栈指针和程序计数器后，以特权线程模式开始运行，默认用 MSP。函数名里的 Handler 只是启动文件中的符号名。普通异常被受理后执行服务程序才进入处理模式，不能单凭名称判模式。",
        "source": "S14:p.18-19,28-29,42"
    },
    {
        "id": "Q257",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-03",
        "type": "single",
        "tag": "core",
        "stem": "调试快照中 IPSR 的异常号字段为 0，而 APSR 的 Z 位为 1。哪种判断有依据？",
        "options": [
            "当前正在处理 0 号外部中断",
            "当前一定正在使用 PSP",
            "当前为线程模式，零标志已置位",
            "当前一定是非特权级"
        ],
        "answer": 2,
        "explanation": "IPSR 为 0 表明没有正在执行的异常，因而是线程模式。Z 属于运算状态，反映最近一次更新它的运算是否得到零。要判断特权级和线程用栈还需分别看 CONTROL 的相关位，不能从这两个字段推断。",
        "source": "S14:p.24-26 · 同学详解 §02"
    },
    {
        "id": "Q258",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-03",
        "type": "single",
        "tag": "trap",
        "stem": "某芯片仅实现优先级字段的高 4 位，全部用于抢占。要求 BASEPRI 从逻辑优先级号 5 起屏蔽，原始寄存器值应写什么？",
        "options": [
            "0x05",
            "0x40",
            "0xA0",
            "0x50"
        ],
        "answer": 3,
        "explanation": "4 个有效位在位 7 至位 4。逻辑编号 5 是 0101，左移 4 位得到 0101 0000，即 0x50。直接写 0x05 的有效高四位为零，等效于未设置 BASEPRI 门槛。编号 5 本身也在屏蔽范围内。",
        "source": "S14:p.27 · S11:p.16,20"
    },
    {
        "id": "Q259",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-03",
        "type": "single",
        "tag": "trap",
        "stem": "仅有两个普通外部中断，逻辑优先级号分别为 1、6。若 PRIMASK=1，同时将 BASEPRI 从非零改为 0，哪个可立即通过这两级屏蔽？",
        "options": [
            "两个都不能",
            "只有 1 号优先级的中断",
            "只有 6 号优先级的中断",
            "两个都能"
        ],
        "answer": 0,
        "explanation": "BASEPRI 清零只撤销该寄存器设置的优先级门槛。PRIMASK 仍挡住所有可配置优先级的普通中断，因此两者都不能进入处理。排查时应逐个检查屏蔽条件，不能把任意一个开关的放行当成最终允许。",
        "source": "S14:p.27 · 同学详解 §02"
    },
    {
        "id": "Q260",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-04",
        "type": "single",
        "tag": "core",
        "stem": "线程使用 PSP，初值为 0x20001000，MSP 初值为 0x20002000。进入第一层中断后又被更高优先级中断抢占。两次均只自动压入 8 个字，无额外压栈或对齐填充。第二层刚进入时，PSP、MSP 依次为多少？",
        "options": [
            "0x20001000、0x20001FC0",
            "0x20000FE0、0x20002000",
            "0x20000FE0、0x20001FE0",
            "0x20000FC0、0x20002000"
        ],
        "answer": 2,
        "explanation": "每帧占 8×4=32 字节，即 0x20。第一次打断线程，原线程用 PSP，故 PSP 减至 0x20000FE0。第一层服务已在处理模式使用 MSP，第二次压栈时减的是 MSP，得到 0x20001FE0。两次压栈应分别看被打断时用的栈。",
        "source": "S14:p.34-36 · S11:p.25-26 · 同学详解 §23"
    },
    {
        "id": "Q261",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-04",
        "type": "judge",
        "tag": "core",
        "stem": "将一个可重定位函数从 Code 区复制到允许执行的片上 SRAM，随后跳到 SRAM 中运行。按课件 Cortex-M4 总线图，该函数在新位置取指时改走 System 总线。",
        "options": [
            "正确",
            "错误"
        ],
        "answer": 0,
        "explanation": "取指通路还要看当前执行地址。原先从 Code 区取指走 ICode，跳转后 PC 指向 SRAM 区，那里取指和读写数据都走 System 总线。复制完成但尚未跳转时，仍从原地址取指，不能把复制动作本身当成执行位置的切换。",
        "source": "S14:p.30-32"
    },
    {
        "id": "Q262",
        "chapter": "ch02",
        "chapter_name": "第2章 ARM Cortex-M 微处理器",
        "kp_id": "ch02-04",
        "type": "single",
        "tag": "trap",
        "stem": "调试器已定位到某异常的向量表项，表项地址为 0x08000070，读出的 32 位值为 0x08001235。异常服务程序实际第一条指令在哪？",
        "options": [
            "0x08001235",
            "0x08001236",
            "0x08000070",
            "0x08001234"
        ],
        "answer": 3,
        "explanation": "0x08000070 只是存放入口信息的位置，要先读取它的内容。向量值最低位 1 表示 Thumb 状态，真正的取指地址将该位清零，因此是 0x08001234。处理器并不从表项本身开始顺序执行服务代码。",
        "source": "S14:p.39-44"
    },
]

assert (0x20007FFF - 0x20007C00 + 1) == 1024
assert (0x20007FFF + 1) == 0x20008000

# 计算验算
assert [level for level in [0,2,3,5] if level >= 3] == [3,5]
assert 0x20008000 - 4 == 0x20007FFC
assert 0x100 | 1 == 0x101

# 计算验算
assert 0x08000100+(16+32)//8==0x08000106
assert 5<<4==0x50 and (0x05 & 0xf0)==0
assert 0x20001000-8*4==0x20000fe0 and 0x20002000-8*4==0x20001fe0
assert 0x08001235 & ~1 == 0x08001234

# 计算验算
assert set(range(3,16)) - set(range(5,16)) == {3,4}
assert 0x1002+4 == 0x1006

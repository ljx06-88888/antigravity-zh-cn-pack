import os, sys, shutil, struct, json, hashlib, time, logging

# ============================================================================
# Google Antigravity 2.0 永久自适应简体中文汉化补丁器 (Self-Healing Patcher)
# 特点：
# 1. 自动识别 Antigravity 版本变化：当软件更新覆盖 app.asar 时，自动重新注入汉化
# 2. 基于 SHA-256 指纹判断：已汉化则秒级跳过（0 写入），未汉化则自动备份原版并打补丁
# 3. 容错重试：若软件刚更新完正在释放文件锁，自动重试等待写入成功
# ============================================================================

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DICT_PATH = os.path.join(SCRIPT_DIR, "zh_dict.json")
LOG_PATH = os.path.join(SCRIPT_DIR, "patcher.log")

ASAR_PATH = os.path.expandvars(r"%LOCALAPPDATA%\Programs\antigravity\resources\app.asar")
BACKUP_PATH = os.path.expandvars(r"%LOCALAPPDATA%\Programs\antigravity\resources\app.asar.orig.bak")
PATCH_MARKER = b"installAntigravityZhCnLocalization_v2"

logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    encoding="utf-8",
)

ZH_CN_ENGINE_TEMPLATE = r"""
// ============================================================================
// Google Antigravity 2.0 简体中文界面实时汉化引擎 v2.1 (Self-Healing zh-cn-pack)
// ============================================================================
function installAntigravityZhCnLocalization_v2() {
    const g = globalThis;
    if (!g.document || (g.top && g.self && g.top !== g.self)) {
        return;
    }

    const EXACT_MAP = __ZH_DICT_JSON__;

    const LOWER_MAP = Object.create(null);
    for (const k of Object.keys(EXACT_MAP)) {
        const lk = k.toLowerCase();
        if (!(lk in LOWER_MAP)) {
            LOWER_MAP[lk] = EXACT_MAP[k];
        }
    }

    const REGEX_RULES = [
        [/^just now$/i, () => "刚刚"],
        [/^(\d+)\s*s(?:ec(?:ond)?s?)?\s+ago$/i, (m) => `${m[1]} 秒前`],
        [/^(\d+)\s*m(?:in(?:ute)?s?)?\s+ago$/i, (m) => `${m[1]} 分钟前`],
        [/^(\d+)\s*h(?:our)?s?\s+ago$/i, (m) => `${m[1]} 小时前`],
        [/^(\d+)\s*d(?:ay)?s?\s+ago$/i, (m) => `${m[1]} 天前`],
        [/^(\d+)\s*w(?:eek)?s?\s+ago$/i, (m) => `${m[1]} 周前`],
        [/^(\d+)\s*mo(?:nth)?s?\s+ago$/i, (m) => `${m[1]} 个月前`],
        [/^Thought for (< ?\d+|\d+(?:\.\d+)?)\s*s(?:ec(?:ond)?s?)?$/i, (m) => `已思考 ${m[1]} 秒`],
        [/^Thought for (\d+)\s*m\s*(\d+)\s*s$/i, (m) => `已思考 ${m[1]} 分 ${m[2]} 秒`],
        [/^Ran for (< ?\d+|\d+(?:\.\d+)?)\s*s(?:ec(?:ond)?s?)?$/i, (m) => `耗时 ${m[1]} 秒`],
        [/^Running for (\d+)\s*s$/i, (m) => `已运行 ${m[1]} 秒`],
        [/^(\d+)\s+tools?\s+enabled$/i, (m) => `${m[1]} 个工具已启用`],
        [/^(\d+)\s+tools?\s+disabled$/i, (m) => `${m[1]} 个工具已禁用`],
        [/^(\d+)\s+files?\s+changed$/i, (m) => `${m[1]} 个文件已变更`],
        [/^(\d+)\s+files?\s+modified$/i, (m) => `${m[1]} 个文件已修改`],
        [/^(\d+)\s+files?$/i, (m) => `${m[1]} 个文件`],
        [/^(\d+)\s+steps?$/i, (m) => `${m[1]} 个步骤`],
        [/^(\d+)\s+results?$/i, (m) => `${m[1]} 条结果`],
        [/^(\d+)\s+matches?$/i, (m) => `${m[1]} 个匹配项`],
        [/^(\d+)\s+comments?$/i, (m) => `${m[1]} 条评论`],
        [/^(\d+)\s+messages?\s+queued$/i, (m) => `${m[1]} 条消息排队中`],
        [/^(\d+)\s+queued\s+messages?$/i, (m) => `${m[1]} 条排队消息`],
        [/^(\d+)\s+conversations?$/i, (m) => `${m[1]} 个对话`],
        [/^(\d+)\s+agents?\s+running$/i, (m) => `${m[1]} 个智能体运行中`],
        [/^(\d+)\s+subagents?$/i, (m) => `${m[1]} 个子智能体`],
        [/^(\d+)\s+tasks?\s+running$/i, (m) => `${m[1]} 个任务运行中`],
        [/^(\d+)\s+background\s+tasks?$/i, (m) => `${m[1]} 个后台任务`],
        [/^(\d+)\s+terminals?$/i, (m) => `${m[1]} 个终端`],
        [/^(\d+)\s+plugins?$/i, (m) => `${m[1]} 个插件`],
        [/^(\d+)\s+skills?$/i, (m) => `${m[1]} 个技能`],
        [/^(\d+)\s+rules?$/i, (m) => `${m[1]} 条规则`],
        [/^(\d+)\s+servers?$/i, (m) => `${m[1]} 个服务器`],
        [/^(\d+)\s+selected$/i, (m) => `已选择 ${m[1]} 项`],
        [/^(\d+)\s+lines?$/i, (m) => `${m[1]} 行`],
        [/^Build with (.+) Plugins$/i, (m) => `使用 ${m[1]} 构建 (官方插件集)`],
        [/^Select Sidebar Item (\d+)$/i, (m) => `选择侧边栏第 ${m[1]} 项`],
        [/^Show (\d+) more$/i, (m) => `展开其余 ${m[1]} 项`],
        [/^Hide (\d+) items?$/i, (m) => `收起 ${m[1]} 项`],
        [/^View (\d+) more$/i, (m) => `查看更多 (${m[1]})`],
        [/^Open in (.+)$/i, (m) => `在 ${m[1]} 中打开`],
        [/^Ask (.+) anything\.\.\.$/i, (m) => `向 ${m[1]} 提问或下达任务...`],
        [/^Ask anything\.\.\.$/i, () => "输入任何问题或任务指令..."],
        [/^Ask anything$/i, () => "输入任何问题或任务指令"],
        [/^Message (.+)\.\.\.$/i, (m) => `给 ${m[1]} 发消息...`],
        [/^Search (.+)\.\.\.$/i, (m) => `搜索 ${m[1]}...`],
        [/^Delete "(.+)"\?$/i, (m) => `确定删除“${m[1]}”吗？`],
        [/^Remove "(.+)"\?$/i, (m) => `确定移除“${m[1]}”吗？`],
        [/^Rename "(.+)"$/i, (m) => `重命名“${m[1]}”`],
        [/^Disable (.+) tool for (.+)$/i, (m) => `为 ${m[2]} 禁用工具 ${m[1]}`],
        [/^Enable (.+) tool for (.+)$/i, (m) => `为 ${m[2]} 启用工具 ${m[1]}`],
        [/^Auth code for (.+)$/i, (m) => `${m[1]} 的授权码`],
        [/^(\d+)% of context used$/i, (m) => `上下文已使用 ${m[1]}%`],
        [/^(\d+)% used$/i, (m) => `已使用 ${m[1]}%`],
        [/^Inherits your Global Permissions when working (.+)\.$/i, (m) => `在 ${m[1]} 工作时继承全局权限设置。`],
        [/^(.+) \(experimental\)$/i, (m) => `${m[1]} (实验性)`],
        [/^(.+) \(Read-Only\)$/i, (m) => `${m[1]} (只读)`],
        [/^(.+) \(Recommended\)$/i, (m) => `${m[1]} (推荐)`],
        [/^\(Recommended\)\s*(.+)$/i, (m) => `(推荐) ${m[1]}`],
    ];

    const ATTR_NAMES = ["placeholder", "title", "aria-label", "data-tooltip-content"];
    const SKIP_TAGS = new Set(["SCRIPT", "STYLE", "NOSCRIPT", "PRE", "CODE", "TEXTAREA", "SVG", "PATH"]);

    function translateString(str) {
        if (!str || typeof str !== "string") return null;
        if (/[\u4e00-\u9fff]/.test(str)) return null;
        const trimmed = str.trim();
        if (!trimmed || trimmed.length > 260) return null;

        if (Object.prototype.hasOwnProperty.call(EXACT_MAP, trimmed)) {
            return str.replace(trimmed, EXACT_MAP[trimmed]);
        }

        const norm = trimmed
            .replace(/\u2019/g, "'")
            .replace(/\u2018/g, "'")
            .replace(/\u201c/g, '"')
            .replace(/\u201d/g, '"')
            .replace(/\u2026/g, "...");
        if (norm !== trimmed && Object.prototype.hasOwnProperty.call(EXACT_MAP, norm)) {
            return str.replace(trimmed, EXACT_MAP[norm]);
        }

        if (norm.length <= 60) {
            const lower = norm.toLowerCase();
            if (Object.prototype.hasOwnProperty.call(LOWER_MAP, lower)) {
                return str.replace(trimmed, LOWER_MAP[lower]);
            }
            if (lower.endsWith(":") || lower.endsWith("...")) {
                const suffix = lower.endsWith(":") ? "：" : "...";
                const stem = lower.endsWith(":") ? lower.slice(0, -1).trim() : lower.slice(0, -3).trim();
                if (stem && Object.prototype.hasOwnProperty.call(LOWER_MAP, stem)) {
                    return str.replace(trimmed, LOWER_MAP[stem] + suffix);
                }
            }
        }

        for (let i = 0; i < REGEX_RULES.length; i++) {
            const [re, fn] = REGEX_RULES[i];
            const m = re.exec(norm);
            if (m) {
                return str.replace(trimmed, fn(m));
            }
        }

        return null;
    }

    function shouldSkipElement(el) {
        if (!el || el.nodeType !== 1) return false;
        if (SKIP_TAGS.has(el.tagName)) return true;
        if (el.isContentEditable) return true;
        const cls = typeof el.className === "string" ? el.className : "";
        if (cls && (
            cls.includes("material-symbols") ||
            cls.includes("material-icons") ||
            cls.includes("monaco-editor") ||
            cls.includes("xterm") ||
            cls.includes("prism-code") ||
            cls.includes("shiki") ||
            cls.includes("cm-editor") ||
            cls.includes("ProseMirror")
        )) {
            return true;
        }
        return false;
    }

    function isInsideSkippedAncestor(node) {
        let cur = node && node.nodeType === 1 ? node : node?.parentElement;
        let depth = 0;
        while (cur && depth < 12) {
            if (shouldSkipElement(cur)) return true;
            cur = cur.parentElement;
            depth++;
        }
        return false;
    }

    const observedRoots = new WeakSet();

    function translateNode(root) {
        if (!root) return;
        if (root.nodeType === 3) {
            const parent = root.parentElement;
            if (parent && !isInsideSkippedAncestor(parent)) {
                const translated = translateString(root.nodeValue);
                if (translated && translated !== root.nodeValue) {
                    root.nodeValue = translated;
                }
            }
            return;
        }
        if (root.nodeType === 1) {
            if (shouldSkipElement(root)) return;
            for (let i = 0; i < ATTR_NAMES.length; i++) {
                const attr = ATTR_NAMES[i];
                if (root.hasAttribute && root.hasAttribute(attr)) {
                    const val = root.getAttribute(attr);
                    const translated = translateString(val);
                    if (translated && translated !== val) {
                        root.setAttribute(attr, translated);
                    }
                }
            }
            if (root.shadowRoot) {
                observeRoot(root.shadowRoot);
                translateNode(root.shadowRoot);
            }
        }
        const children = root.childNodes;
        if (children && children.length > 0) {
            for (let i = 0; i < children.length; i++) {
                translateNode(children[i]);
            }
        }
    }

    let scheduled = false;
    const pendingNodes = new Set();

    function flushTranslations() {
        scheduled = false;
        if (pendingNodes.size === 0) return;
        const nodes = Array.from(pendingNodes);
        pendingNodes.clear();
        for (let i = 0; i < nodes.length; i++) {
            translateNode(nodes[i]);
        }
    }

    function scheduleTranslate(node) {
        pendingNodes.add(node);
        if (!scheduled) {
            scheduled = true;
            const raf = g.requestAnimationFrame || ((cb) => setTimeout(cb, 16));
            raf(flushTranslations);
        }
    }

    function observeRoot(target) {
        if (!target || observedRoots.has(target) || typeof g.MutationObserver !== "function") return;
        observedRoots.add(target);
        const obs = new g.MutationObserver((mutations) => {
            for (let i = 0; i < mutations.length; i++) {
                const m = mutations[i];
                if (m.type === "childList") {
                    for (let j = 0; j < m.addedNodes.length; j++) {
                        scheduleTranslate(m.addedNodes[j]);
                    }
                } else if (m.type === "characterData" && m.target) {
                    scheduleTranslate(m.target);
                } else if (m.type === "attributes" && m.target) {
                    scheduleTranslate(m.target);
                }
            }
        });
        obs.observe(target, {
            childList: true,
            subtree: true,
            characterData: true,
            attributes: true,
            attributeFilter: ATTR_NAMES
        });
    }

    const startObserver = () => {
        const root = g.document?.body || g.document?.documentElement;
        if (!root) return;
        observeRoot(root);
        translateNode(root);
        let passes = 0;
        const timer = setInterval(() => {
            passes++;
            translateNode(g.document?.body);
            if (passes >= 6) clearInterval(timer);
        }, 800);
    };

    if (g.document.readyState === "loading") {
        g.document.addEventListener("DOMContentLoaded", startObserver, { once: true });
    } else {
        startObserver();
    }
    g.addEventListener?.("load", () => translateNode(g.document?.body));
}
try {
    installAntigravityZhCnLocalization_v2();
} catch (e) {
    console.error("[zh-cn-pack] Localization init error:", e);
}
"""


def is_already_patched(asar_file: str) -> bool:
    try:
        with open(asar_file, "rb") as f:
            u0, u1, u2, u3 = struct.unpack("<IIII", f.read(16))
            base = 8 + u1
            h = json.loads(f.read(u3).decode("utf-8", errors="ignore").rstrip("\x00"))
            preload_info = h["files"]["dist"]["files"]["preload.js"]
            f.seek(base + int(preload_info["offset"]))
            content = f.read(int(preload_info["size"]))
            return PATCH_MARKER in content
    except Exception:
        return False


def patch_asar(force: bool = False) -> bool:
    if not os.path.exists(ASAR_PATH):
        logging.warning("app.asar not found at %s", ASAR_PATH)
        return False

    if not force and is_already_patched(ASAR_PATH):
        print("ALREADY_PATCHED")
        return False

    with open(DICT_PATH, "r", encoding="utf-8") as f:
        zh_dict = json.load(f)
    dict_json_str = json.dumps(zh_dict, ensure_ascii=False)
    inject_script = ZH_CN_ENGINE_TEMPLATE.replace("__ZH_DICT_JSON__", dict_json_str)

    # Always patch from current unpatched app.asar (or backup if force-repatching an already patched file)
    source_path = BACKUP_PATH if (force and is_already_patched(ASAR_PATH) and os.path.exists(BACKUP_PATH)) else ASAR_PATH
    if source_path == ASAR_PATH and not is_already_patched(ASAR_PATH):
        try:
            shutil.copy2(ASAR_PATH, BACKUP_PATH)
        except Exception as e:
            logging.warning("Backup failed (non-fatal): %s", e)

    with open(source_path, "rb") as f:
        raw = f.read()

    pickle_size = struct.unpack("<I", raw[4:8])[0]
    header_size = struct.unpack("<I", raw[12:16])[0]
    base_offset = 8 + pickle_size
    header_json = raw[16:16 + header_size].decode("utf-8", errors="ignore").rstrip("\x00")
    header = json.loads(header_json)

    def read_file(parts):
        node = header
        for p in parts:
            node = node["files"][p]
        offset = int(node["offset"])
        size = int(node["size"])
        return raw[base_offset + offset : base_offset + offset + size].decode("utf-8")

    preload_js = read_file(["dist", "preload.js"])
    if "installAntigravityZhCnLocalization_v2" not in preload_js:
        preload_js = preload_js + "\n" + inject_script

    menu_js = read_file(["dist", "menu.js"])
    for old, new in [
        ("label: item.label || 'Actual Size'", "label: '实际大小 (Actual Size)'"),
        ("label: item.label || 'Zoom In'", "label: '放大 (Zoom In)'"),
        ("label: 'Zoom In'", "label: '放大 (Zoom In)'"),
        ("label: item.label || 'Zoom Out'", "label: '缩小 (Zoom Out)'"),
        ("label: 'New Window'", "label: '新建窗口 (New Window)'"),
        ("label: 'Docs'", "label: '官方文档 (Docs)'"),
        ("label: 'Connect to WSL'", "label: '连接到 WSL'"),
        ("label: 'Reopen Locally'", "label: '在本地重新打开'"),
    ]:
        menu_js = menu_js.replace(old, new)

    tray_js = read_file(["dist", "tray.js"])
    tray_js = tray_js.replace(
        "countItem.label =\n                (count > 0 ? `${count}` : 'No') +\n                    ' agent' +\n                    (count === 1 ? '' : 's') +\n                    ' running';",
        "countItem.label = count > 0 ? `${count} 个智能体正在运行` : '暂无运行中的智能体';"
    )

    main_js = read_file(["dist", "main.js"])
    for old, new in [
        ("label: 'No agents running'", "label: '暂无运行中的智能体'"),
        ("label: `Open ${electron_1.app.getName()}`", "label: `打开 ${electron_1.app.getName()}`"),
        ("label: 'Quit'", "label: '退出 (Quit)'"),
        ("label: 'New Window'", "label: '新建窗口'"),
        ("buttons: ['Cancel', 'Quit']", "buttons: ['取消', '退出']"),
        ("title: 'Confirm Quit'", "title: '确认退出'"),
        ("message: 'Are you sure you want to quit?'", "message: '确定要退出 Antigravity 吗？'"),
        ("detail: 'There may be agents or background tasks running.'", "detail: '后台可能仍有智能体或任务正在运行。'"),
    ]:
        main_js = main_js.replace(old, new)

    patched_files = {
        "/dist/preload.js": preload_js.encode("utf-8"),
        "/dist/menu.js": menu_js.encode("utf-8"),
        "/dist/tray.js": tray_js.encode("utf-8"),
        "/dist/main.js": main_js.encode("utf-8"),
    }

    new_payloads = bytearray()

    def rebuild_tree(node, prefix=""):
        for k, v in node.get("files", {}).items():
            p = f"{prefix}/{k}"
            if "files" in v:
                rebuild_tree(v, p)
            elif v.get("unpacked"):
                continue
            else:
                if p in patched_files:
                    content_bytes = patched_files[p]
                else:
                    old_offset = int(v["offset"])
                    old_size = int(v["size"])
                    content_bytes = raw[base_offset + old_offset : base_offset + old_offset + old_size]
                new_offset = len(new_payloads)
                new_payloads.extend(content_bytes)
                v["offset"] = str(new_offset)
                v["size"] = len(content_bytes)
                if p in patched_files and "integrity" in v:
                    del v["integrity"]

    rebuild_tree(header)

    new_header_str = json.dumps(header, separators=(",", ":")).encode("utf-8")
    header_len = len(new_header_str)
    padded_header_len = (header_len + 3) & ~3
    padding = b"\x00" * (padded_header_len - header_len)
    header_pickle_payload_size = 4 + padded_header_len
    header_pickle_total_size = 4 + header_pickle_payload_size

    tmp_path = ASAR_PATH + ".zh_tmp"
    with open(tmp_path, "wb") as out:
        out.write(struct.pack("<IIII", 4, header_pickle_total_size, header_pickle_payload_size, header_len))
        out.write(new_header_str)
        out.write(padding)
        out.write(new_payloads)

    for attempt in range(5):
        try:
            shutil.move(tmp_path, ASAR_PATH)
            logging.info("Successfully patched app.asar (%d bytes, %d dict entries)", os.path.getsize(ASAR_PATH), len(zh_dict))
            print(f"PATCHED_SUCCESS ({len(zh_dict)} entries)")
            return True
        except Exception as e:
            logging.warning("Move attempt %d failed: %s", attempt + 1, e)
            time.sleep(1.5)
    return False


if __name__ == "__main__":
    force = "--force" in sys.argv
    if "--watch" in sys.argv:
        logging.info("Starting Antigravity zh-cn auto-patch watcher...")
        while True:
            try:
                patch_asar(force=False)
            except Exception as e:
                logging.error("Watcher error: %s", e)
            time.sleep(15)
    else:
        patch_asar(force=force)

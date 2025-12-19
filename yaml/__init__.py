def safe_load(s):
    # Very small YAML-like safe loader for key: value pairs; used only for tests if needed
    if isinstance(s, str):
        d = {}
        for line in s.splitlines():
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            if ':' in line:
                k, v = line.split(':', 1)
                d[k.strip()] = v.strip()
        return d
    return {}

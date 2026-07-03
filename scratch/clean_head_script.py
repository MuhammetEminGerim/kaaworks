with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

clean_script = """<head><script>
(function() {
    Object.defineProperty(Object.prototype, 'locomotiveScroll', {
        set: function(val) {
            this.__locomotiveScroll = val;
            window.__locomotiveScrollInstance = val;
            if (val && val.lenisInstance) {
                window.__lenisInstance = val.lenisInstance;
            }
        },
        get: function() {
            return this.__locomotiveScroll;
        },
        configurable: true
    });

    Object.defineProperty(Element.prototype, 'swiper', {
        set: function(val) {
            this.__swiper = val;
            if (val) {
                if (val.params) {
                    val.params.allowTouchMove = true;
                    val.params.simulateTouch = true;
                    val.params.grabCursor = true;
                }
                val.allowTouchMove = true;
            }
        },
        get: function() {
            return this.__swiper;
        },
        configurable: true
    });
})();
</script><meta charset="utf-8"/>"""

head_idx = content.find("<head>")
meta_idx = content.find('<meta charset="utf-8"/>')

if head_idx != -1 and meta_idx != -1:
    content = content[:head_idx] + clean_script + content[meta_idx + len('<meta charset="utf-8"/>'):]
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(content)
    print("Successfully cleaned up nested script tag in <head>!")
else:
    print("Could not find <head> or <meta charset='utf-8'/>")

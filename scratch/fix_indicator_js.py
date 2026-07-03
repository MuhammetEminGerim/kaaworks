with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Add a MutationObserver script that forces indicator styling on every change
observer_script = """
<script>
// Force indicator to match bordo navbar
(function() {
    function styleIndicator() {
        var el = document.getElementById('indicator');
        if (el) {
            el.style.setProperty('background-color', 'rgba(255,255,255,0.15)', 'important');
            el.style.setProperty('border', 'none', 'important');
            el.style.setProperty('box-shadow', 'none', 'important');
            el.style.setProperty('border-color', 'transparent', 'important');
        }
    }
    // Run on load
    styleIndicator();
    // Run on any DOM change (catches JS animations)
    var observer = new MutationObserver(styleIndicator);
    var target = document.getElementById('indicator');
    if (target) {
        observer.observe(target, { attributes: true, attributeFilter: ['style'] });
    }
    // Also run periodically for first few seconds
    var interval = setInterval(styleIndicator, 100);
    setTimeout(function() { clearInterval(interval); }, 5000);
})();
</script>
"""

# Insert before </body>
content = content.replace('</body>', observer_script + '\n</body>')

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("MutationObserver script added - indicator will always match bordo navbar!")

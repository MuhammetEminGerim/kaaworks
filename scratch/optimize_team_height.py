with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

team_compact_css = """/* Architectural What We Do / Studio Section Styles - Optimized Compact Height */
.s.is--team {
    padding-top: 7rem !important;
    padding-bottom: 12rem !important;
    background-color: #FAF5F5 !important;
    position: relative;
    z-index: 2;
    scroll-margin-top: 2rem;
}
.team__header-split {
    display: grid;
    grid-template-columns: 1fr 1.15fr;
    gap: 4.5rem;
    align-items: flex-start;
    margin-bottom: 3.5rem;
}
.team__main-title {
    font-size: 4.2rem;
    line-height: 1.12;
    color: #1B1B1B;
    font-weight: 500;
    margin: 0;
}
.team__header-right {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
}
.team__main-desc {
    font-size: 1.65rem;
    line-height: 1.55;
    color: #444444;
    margin-bottom: 1.6rem;
}
.team__badge {
    display: inline-block;
    padding: 0.65rem 1.5rem;
    background-color: #1B1B1B;
    color: #FFFFFF;
    font-size: 1.25rem;
    font-weight: 500;
    border-radius: 0.4rem;
    letter-spacing: 0.03em;
}
.team__asym-grid {
    display: grid;
    grid-template-columns: 1fr 1fr 2.2fr;
    gap: 2.6rem;
    align-items: stretch;
    margin-bottom: 5.5rem;
}
.team__person-card {
    display: flex;
    flex-direction: column;
}
.team__icon-burst {
    color: #6B1D2F;
    font-size: 1.8rem;
    line-height: 1;
    margin-bottom: 0.6rem;
    font-weight: bold;
}
.team__portrait-w {
    width: 100%;
    aspect-ratio: 1.05 / 1;
    max-height: 24rem;
    border-radius: 0.6rem;
    overflow: hidden;
    background-color: #EAE2E2;
    margin-bottom: 1.2rem;
    box-shadow: 0 6px 16px rgba(0,0,0,0.05);
}
.team__portrait {
    width: 100%;
    height: 100%;
    object-fit: cover;
    filter: grayscale(100%) contrast(1.08);
    transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1), filter 0.6s cubic-bezier(0.16, 1, 0.3, 1);
}
.team__person-card:hover .team__portrait {
    transform: scale(1.06);
    filter: grayscale(0%) contrast(1);
}
.team__person-name {
    font-size: 1.7rem;
    font-weight: 600;
    color: #6B1D2F;
    margin-bottom: 0.3rem;
    transition: color 0.3s ease;
}
.team__person-role {
    font-size: 1.25rem;
    color: #666666;
    font-weight: 400;
}
.team__studio-card {
    display: flex;
    height: 100%;
}
.team__studio-img-w {
    width: 100%;
    height: 100%;
    max-height: 28rem;
    border-radius: 0.6rem;
    overflow: hidden;
    box-shadow: 0 8px 24px rgba(0,0,0,0.06);
}
.team__studio-img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    filter: grayscale(40%) contrast(1.05);
    transition: transform 0.8s cubic-bezier(0.16, 1, 0.3, 1), filter 0.8s cubic-bezier(0.16, 1, 0.3, 1);
}
.team__studio-card:hover .team__studio-img {
    transform: scale(1.04);
    filter: grayscale(0%) contrast(1);
}
.team__quote-w {
    display: flex;
    gap: 3rem;
    align-items: flex-start;
    max-width: 88rem;
    margin: 0 auto;
    padding-top: 4rem;
}
.team__quote-icon {
    font-size: 7rem;
    line-height: 0.75;
    color: #1B1B1B;
    font-family: Ryhmesdisplay, Georgia, serif;
    font-weight: 700;
    flex-shrink: 0;
}
.team__quote-text {
    font-size: 2.1rem;
    line-height: 1.45;
    color: #1B1B1B;
    font-weight: 400;
}
@media screen and (max-width: 991px) {
    .team__header-split {
        grid-template-columns: 1fr;
        gap: 2.5rem;
    }
    .team__asym-grid {
        grid-template-columns: 1fr 1fr;
    }
    .team__studio-card {
        grid-column: 1 / -1;
    }
    .team__studio-img-w {
        max-height: 32rem;
    }
}
@media screen and (max-width: 600px) {
    .team__asym-grid {
        grid-template-columns: 1fr;
    }
    .team__quote-w {
        flex-direction: column;
        gap: 1.5rem;
    }
}
"""

idx_css = content.find("/* Architectural What We Do / Studio Section Styles")
if idx_css != -1:
    idx_css_end = content.find("/* Tighten Contact CTA Section Spacing", idx_css)
    if idx_css_end != -1:
        content = content[:idx_css] + team_compact_css + "\n" + content[idx_css_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Optimized Team section dimensions and padding to prevent photo cutoff.")

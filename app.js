/* 
================================================================================
KAA WORKS - MINIMALIST INTERACTIONS & ARCHITECTURAL GUIDES
================================================================================
*/

document.addEventListener('DOMContentLoaded', () => {

    // -------------------------------------------------------------------------
    // 01. STATE MANAGEMENT & DATA
    // -------------------------------------------------------------------------
    const state = {
        theme: 'blueprint',    // blueprint (Editorial), monolith (Charcoal), fluid (Structural)
        material: 'concrete',  // concrete, steel, glass, wood
        zoom: 1.0,
        gridActive: true,
        currentProcessStep: 1,
        mouseX: 0,
        mouseY: 0,
        blockRotationX: -22,
        blockRotationY: 38
    };

    // Project Details Database
    const projectsData = {
        aura: {
            title: "AURA Pavilion",
            location: "İstanbul, Türkiye",
            year: "2025",
            area: "350 m²",
            materials: "Parametrik Lamine Ahşap, Çelik Ankraj, Akıllı Membran",
            team: "KAA Works (Kürşat A., Aylin G., Alperen K.)",
            image: "assets/project1.png",
            description: `
                <h4>Parametrik Kabuk Sistemleri & Doğayla Uyum</h4>
                <p>Aura Pavilion, İstanbul'un kalbinde kamusal alanı canlandırmak amacıyla tasarlanmış çok işlevli bir açık hava enstalasyonudur. Tasarım, rüzgar yönlerini ve güneş açılarını simüle eden gelişmiş parametrik algoritmalar kullanılarak biçimlendirilmiştir.</p>
                <br>
                <h4>Teknolojik Altyapı ve Sürdürülebilirlik</h4>
                <p>Yapı, CNC makinelerinde sıfır hata payı ile üretilen 142 lamine ahşap elemanın sahada çelik bağlantı noktaları ile birleştirilmesiyle kurulmuştur. Akıllı membran kaplaması, gün ışığı miktarını optimize ederken yağmur suyunu toplayarak pavilion çevresindeki bitki örtüsünün sulanmasında kullanmaktadır.</p>
            `
        },
        nexus: {
            title: "NEXUS Plaza",
            location: "Ankara, Türkiye",
            year: "2024",
            area: "18,200 m²",
            materials: "Ham Brüt Beton C35/45, Yapısal Cam, Eloksallı Alüminyum",
            team: "KAA Works + Arup Engineering",
            image: "assets/project2.png",
            description: `
                <h4>Anıtsal Brütalizm & Kentsel Düğüm Noktası</h4>
                <p>Nexus Plaza, Ankara'nın hızla gelişen iş aksında, brütalist mimarinin ağır kütlesel estetiğini modern yapısal mühendislikle birleştirir. Yapı, üç ana ofis bloğunun farklı açılarla üst üste bindirilmesiyle oluşan dinamik bir konsol sistemine sahiptir.</p>
                <br>
                <h4>Katmanlı Kamusal Alanlar</h4>
                <p>Konsolların altında kalan geniş açıklıklar, kenti binanın içine davet eden yarı açık bir meydan oluşturur. Cephede kullanılan brüt beton paneller, gün ışığının açısına göre binanın gölge oyunlarıyla sürekli değişen bir heykel gibi algılanmasını sağlar.</p>
            `
        },
        vista: {
            title: "VISTA Cliff House",
            location: "İzmir, Türkiye",
            year: "2024",
            area: "450 m²",
            materials: "Yapısal Çelik I-Profilleri, Yansıtıcı Low-E Cam, Yerel Traverten Taş",
            team: "KAA Works (Kürşat A., İç Mimari: Zeynep Y.)",
            image: "assets/project3.png",
            description: `
                <h4>Topoğrafya ile Bütünleşen Arayüz</h4>
                <p>Vista Cliff House, Karaburun yarımadasındaki dik bir uçurumun kenarında konumlanmıştır. Tasarımın temel çıkış noktası, arazinin sert eğimini yok etmek yerine yapıyı bu topoğrafyanın bir uzantısı haline getirmektir.</p>
                <br>
                <h4>Deniz Üzerinde Asılı Yaşam</h4>
                <p>Çelik strüktür sistemi sayesinde evin salon bölümü uçurumdan denize doğru 6 metrelik bir konsol oluşturur. Tamamı yapısal camla kaplı cephe, iç ve dış mekan sınırlarını tamamen ortadan kaldırarak kesintisiz bir Ege manzarası ve yüzerlik hissi sunar.</p>
            `
        },
        kinetic: {
            title: "KINETIC Shells",
            location: "Muğla, Türkiye",
            year: "2026",
            area: "7,500 m²",
            materials: "Parametrik Fiber Takviyeli Beton (UHPC), Kinetik Alüminyum Paneller",
            team: "KAA Works + Parametric Research Lab",
            image: "assets/project4.png",
            description: `
                <h4>Kinetik Cepheler ve Mikroklimatik Uyum</h4>
                <p>Bodrum yarımadasında yer alan bu ekolojik tatil köyü projesi, doğal tepe formlarını taklit eden ince cidarlı beton kabuklardan oluşur. Projenin en belirgin özelliği, günün saatlerine göre açılıp kapanarak ısınmayı önleyen kinetik cephe sistemidir.</p>
                <br>
                <h4>Sıfır Enerjili Yapı Hedefi</h4>
                <p>Dalgalı çatı formu, rüzgarı yönlendirerek doğal havalandırma sağlar ve üzerindeki ince film güneş panelleriyle tesisin tüm enerji ihtiyacını karşılar. Kabuk yapımında kullanılan UHPC malzeme, yapının ömrünü artırırken karbon ayak izini minimize etmiştir.</p>
            `
        }
    };

    const processSteps = [
        {
            num: "1",
            title: "01. Eskiz & Konsept Analizi",
            text: "Her proje, mekana ait verilerin (iklim, rüzgar, manzara, güneş açıları) ve müşterinin ihtiyaç programının derinlemesine analiziyle başlar. İlk fikirler eskiz kağıdı üzerinde ham ve dürüst çizgilerle hayat bulur."
        },
        {
            num: "2",
            title: "02. Parametrik Modelleme",
            text: "Eskizlerin ardından, tasarım dijital algoritmik sistemlere aktarılır. Grasshopper ve özel kodlama araçları kullanılarak topoğrafyaya ve güneş verilerine en uyumlu yapısal formlar parametrik olarak üretilir."
        },
        {
            num: "3",
            title: "03. Detay & Malzeme Seçimi",
            text: "Malzemenin ruhu projenin kimliğidir. Betonun ham dokusu, çeliğin gücü ve camın şeffaflığı milimetrik birleşim detaylarıyla projelendirilir. Mock-up çalışmalarıyla malzeme birleşimleri test edilir."
        },
        {
            num: "4",
            title: "04. Uygulama & Yapım Yönetimi",
            text: "Şantiyedeki yapım süreci, mimari ekibimizin denetiminde CNC ve prefabrikasyon teknolojileriyle yürütülür. Çizilen her çizgi, milimetrik hassasiyetle sahada fiziksel gerçeğe dönüştürülür."
        }
    ];

    const materialSpecs = {
        concrete: "HAM BRÜT BETON C35/45 - PÜRÜZSÜZ KALIP",
        steel: "FIRÇALANMIŞ PASLANMAZ ÇELİK - 316 KALİTE",
        glass: "YAPISAL YANSITICI PANELLER - LOW-E REFLEKTE",
        wood: "AKUSTİK MASİF MEŞE PANEL - DOĞAL YAĞLI"
    };

    // -------------------------------------------------------------------------
    // 02. DOM ELEMENTS
    // -------------------------------------------------------------------------
    const body = document.body;
    const appWrapper = document.getElementById('app-wrapper');
    const conceptButtons = document.querySelectorAll('.btn-concept');
    const materialButtons = document.querySelectorAll('.btn-material');
    const scaleSlider = document.getElementById('scale-slider');
    const scaleValueDisplay = document.getElementById('scale-value');
    const gridToggle = document.getElementById('grid-toggle');
    const dashboard = document.getElementById('architect-dashboard');
    const panelCollapseBtn = document.getElementById('panel-collapse-btn');
    
    // 3D Block
    const interactiveBlock = document.getElementById('interactive-block');
    const interactiveBlockLabel = document.getElementById('interactive-block-label');

    // Canvas
    const canvas = document.getElementById('drafting-canvas');
    const ctx = canvas.getContext('2d');

    // Process Step
    const wheelNodes = document.querySelectorAll('.wheel-node');
    const wheelProgress = document.querySelector('.wheel-circle-progress');
    const processDesc = document.getElementById('process-description');
    const currentStepNum = document.getElementById('current-step-num');
    const btnPrevStep = document.querySelector('.prev-step');
    const btnNextStep = document.querySelector('.next-step');

    // Portfolio
    const filterButtons = document.querySelectorAll('.filter-btn');
    const projectCards = document.querySelectorAll('.project-card');

    // Modal
    const modal = document.getElementById('project-modal');
    const modalContent = document.getElementById('modal-project-content');
    const modalCloseBtn = document.querySelector('.modal-close-btn');
    const modalBackdrop = document.querySelector('.modal-backdrop');

    // Mobile Navigation
    const mobileMenuBtn = document.querySelector('.mobile-menu-btn');
    const mainNav = document.getElementById('main-nav');

    // -------------------------------------------------------------------------
    // 03. INTERACTIVE DESIGN CONTROLLER
    // -------------------------------------------------------------------------
    
    // Collapse Dashboard
    panelCollapseBtn.addEventListener('click', () => {
        dashboard.classList.toggle('collapsed');
    });

    // Theme Selector
    conceptButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const targetTheme = btn.getAttribute('data-theme');
            
            body.classList.remove('theme-blueprint', 'theme-monolith', 'theme-fluid');
            body.classList.add(`theme-${targetTheme}`);
            
            conceptButtons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');

            state.theme = targetTheme;

            // Reset grid states logically based on theme choice
            if (targetTheme === 'blueprint' || targetTheme === 'fluid') {
                state.gridActive = true;
                gridToggle.checked = true;
                body.classList.add('grid-active');
            } else {
                state.gridActive = false;
                gridToggle.checked = false;
                body.classList.remove('grid-active');
            }
            resizeCanvas();
        });
    });

    // Material Selector
    materialButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const targetMat = btn.getAttribute('data-material');
            
            body.classList.remove('material-concrete', 'material-steel', 'material-glass', 'material-wood');
            body.classList.add(`material-${targetMat}`);
            
            materialButtons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');

            state.material = targetMat;
            interactiveBlockLabel.textContent = materialSpecs[targetMat];
            
            triggerBlockSpin();
        });
    });

    // Zoom/Scale Slider
    scaleSlider.addEventListener('input', (e) => {
        const val = parseFloat(e.target.value);
        state.zoom = val;
        
        appWrapper.style.setProperty('--architect-zoom', val);
        
        let ratio = "1:50";
        if (val < 0.9) ratio = "1:100";
        else if (val >= 0.9 && val < 1.0) ratio = "1:75";
        else if (val >= 1.0 && val < 1.1) ratio = "1:50";
        else ratio = "1:25";

        scaleValueDisplay.textContent = ratio;
    });

    // Toggle Grid lines
    gridToggle.addEventListener('change', (e) => {
        const active = e.target.checked;
        state.gridActive = active;
        if (active) {
            body.classList.add('grid-active');
        } else {
            body.classList.remove('grid-active');
        }
    });

    // -------------------------------------------------------------------------
    // 04. SILENT ARCHITECTURAL GUIDES CANVAS (Sessiz Aks Çizimleri)
    // -------------------------------------------------------------------------
    
    function resizeCanvas() {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
    }
    
    window.addEventListener('resize', resizeCanvas);
    resizeCanvas();

    window.addEventListener('mousemove', (e) => {
        state.mouseX = e.clientX;
        state.mouseY = e.clientY;
        
        // Gentle rotation mapping on 3D Block in Hero
        rotate3DBlock(e.clientX, e.clientY);
    });

    // Canvas Draw Loop
    function draw() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);

        if (state.gridActive) {
            if (state.theme === 'blueprint') {
                drawMinimalGrid();
            } else if (state.theme === 'fluid') {
                drawSleekStructureLines();
            }
        }

        requestAnimationFrame(draw);
    }
    requestAnimationFrame(draw);

    // Subtle layout grid (Pencil/Architect lines)
    function drawMinimalGrid() {
        const gridGap = 60;
        
        // Dynamic colors depending on dark/light mode
        const isDark = body.classList.contains('theme-monolith');
        ctx.strokeStyle = isDark ? 'rgba(255, 255, 255, 0.02)' : 'rgba(26, 26, 26, 0.02)';
        ctx.lineWidth = 0.5;

        // Static grid
        for (let x = 0; x < canvas.width; x += gridGap) {
            ctx.beginPath();
            ctx.moveTo(x, 0);
            ctx.lineTo(x, canvas.height);
            ctx.stroke();
        }

        for (let y = 0; y < canvas.height; y += gridGap) {
            ctx.beginPath();
            ctx.moveTo(0, y);
            ctx.lineTo(canvas.width, y);
            ctx.stroke();
        }

        // Extremely faint alignment axis that follows cursor
        ctx.strokeStyle = isDark ? 'rgba(255, 255, 255, 0.06)' : 'rgba(26, 26, 26, 0.06)';
        ctx.lineWidth = 0.5;
        
        ctx.beginPath();
        ctx.moveTo(0, state.mouseY);
        ctx.lineTo(canvas.width, state.mouseY);
        ctx.stroke();

        ctx.beginPath();
        ctx.moveTo(state.mouseX, 0);
        ctx.lineTo(state.mouseX, canvas.height);
        ctx.stroke();
    }

    // Concept 3: Slow structural wave layout lines
    let waveOffset = 0;
    function drawSleekStructureLines() {
        waveOffset += 0.002; // Very slow and calm
        const isDark = body.classList.contains('theme-monolith');
        ctx.strokeStyle = isDark ? 'rgba(255, 255, 255, 0.03)' : 'rgba(30, 44, 51, 0.04)';
        ctx.lineWidth = 0.8;

        ctx.beginPath();
        const amplitude = 30;
        const frequency = 0.0008;

        for (let x = 0; x < canvas.width; x += 15) {
            const y = canvas.height / 2 + Math.sin(x * frequency + waveOffset) * amplitude;
            if (x === 0) {
                ctx.moveTo(x, y);
            } else {
                ctx.lineTo(x, y);
            }
        }
        ctx.stroke();
    }

    // -------------------------------------------------------------------------
    // 05. 3D BLOCK INTERACTION (Ham Malzeme Küpü)
    // -------------------------------------------------------------------------
    
    function rotate3DBlock(x, y) {
        if (!interactiveBlock) return;
        
        const centerX = window.innerWidth / 2;
        const centerY = window.innerHeight / 2;
        
        const deltaX = (x - centerX) / centerX;
        const deltaY = (y - centerY) / centerY;

        // Gentle rotate angles
        const rotY = 38 + deltaX * 25;
        const rotX = -22 - deltaY * 25;

        state.blockRotationX = rotX;
        state.blockRotationY = rotY;

        interactiveBlock.style.transform = `rotateX(${rotX}deg) rotateY(${rotY}deg)`;
    }

    function triggerBlockSpin() {
        if (!interactiveBlock) return;
        
        interactiveBlock.style.transition = 'transform 0.6s cubic-bezier(0.16, 1, 0.3, 1)';
        interactiveBlock.style.transform = `rotateX(${state.blockRotationX + 360}deg) rotateY(${state.blockRotationY + 360}deg)`;
        
        setTimeout(() => {
            if (interactiveBlock) {
                interactiveBlock.style.transition = 'transform 0.1s ease';
                interactiveBlock.style.transform = `rotateX(${state.blockRotationX}deg) rotateY(${state.blockRotationY}deg)`;
            }
        }, 600);
    }

    // -------------------------------------------------------------------------
    // 06. PROCESS WHEEL INTERACTION (Süreç Yönetimi)
    // -------------------------------------------------------------------------
    
    function updateProcessStep(step) {
        state.currentProcessStep = step;
        
        wheelNodes.forEach(node => {
            const nodeStep = parseInt(node.getAttribute('data-step'));
            if (nodeStep === step) {
                node.classList.add('active');
            } else {
                node.classList.remove('active');
            }
        });

        // Circle progress svg offset mapping
        const percentage = step / 4;
        const offset = 691 - (691 * percentage);
        wheelProgress.style.strokeDashoffset = offset;

        const details = processSteps[step - 1];
        processDesc.style.opacity = 0;
        
        setTimeout(() => {
            processDesc.innerHTML = `
                <h3 class="process-step-title">${details.title}</h3>
                <p class="process-step-text">${details.text}</p>
            `;
            processDesc.style.opacity = 1;
        }, 200);

        currentStepNum.textContent = step;
    }

    wheelNodes.forEach(node => {
        node.addEventListener('click', () => {
            const step = parseInt(node.getAttribute('data-step'));
            updateProcessStep(step);
        });
    });

    btnPrevStep.addEventListener('click', () => {
        let step = state.currentProcessStep - 1;
        if (step < 1) step = 4;
        updateProcessStep(step);
    });

    btnNextStep.addEventListener('click', () => {
        let step = state.currentProcessStep + 1;
        if (step > 4) step = 1;
        updateProcessStep(step);
    });

    // Start with Step 1
    updateProcessStep(1);

    // -------------------------------------------------------------------------
    // 07. PORTFOLIO FILTERING
    // -------------------------------------------------------------------------
    
    filterButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const filter = btn.getAttribute('data-filter');
            
            filterButtons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');

            projectCards.forEach(card => {
                const category = card.getAttribute('data-category');
                
                if (filter === 'all' || category === filter) {
                    card.style.display = 'flex';
                    setTimeout(() => {
                        card.style.opacity = '1';
                        card.style.transform = 'scale(1)';
                    }, 50);
                } else {
                    card.style.opacity = '0';
                    card.style.transform = 'scale(0.98)';
                    setTimeout(() => {
                        card.style.display = 'none';
                    }, 300);
                }
            });
        });
    });

    // -------------------------------------------------------------------------
    // 08. PROJECT DETAIL MODAL (Lüks Detay Açıcı)
    // -------------------------------------------------------------------------
    
    const detailButtons = document.querySelectorAll('.btn-project-detail');
    
    function openModal(projectId) {
        const data = projectsData[projectId];
        if (!data) return;

        modalContent.innerHTML = `
            <div class="modal-project-header">
                <span class="modal-project-meta">${data.location.toUpperCase()} // ${data.year}</span>
                <h3 class="modal-project-title">${data.title}</h3>
            </div>
            
            <div class="modal-project-img" style="background-image: url('${data.image}')"></div>
            
            <div class="modal-project-grid">
                <div class="project-spec-list">
                    <div class="spec-item">
                        <span class="spec-label">ALAN</span>
                        <span class="spec-value">${data.area}</span>
                    </div>
                    <div class="spec-item">
                        <span class="spec-label">MALZEMELER</span>
                        <span class="spec-value">${data.materials}</span>
                    </div>
                    <div class="spec-item">
                        <span class="spec-label">MİMARİ EKİBİ</span>
                        <span class="spec-value">${data.team}</span>
                    </div>
                </div>
                
                <div class="project-full-desc">
                    ${data.description}
                </div>
            </div>
        `;

        modal.classList.add('active');
        document.body.style.overflow = 'hidden';
    }

    function closeModal() {
        modal.classList.remove('active');
        document.body.style.overflow = 'auto';
    }

    detailButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const pId = btn.getAttribute('data-project');
            openModal(pId);
        });
    });

    modalCloseBtn.addEventListener('click', closeModal);
    modalBackdrop.addEventListener('click', closeModal);
    
    window.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') closeModal();
    });

    // -------------------------------------------------------------------------
    // 09. DYNAMIC FORM SUBMIT
    // -------------------------------------------------------------------------
    const contactForm = document.getElementById('contact-form');
    if (contactForm) {
        contactForm.addEventListener('submit', (e) => {
            e.preventDefault();
            
            const btnSubmit = contactForm.querySelector('.btn-submit');
            const originalText = btnSubmit.innerHTML;
            
            btnSubmit.innerHTML = `<span class="btn-text">GÖNDERİLİYOR...</span>`;
            btnSubmit.style.pointerEvents = 'none';
            btnSubmit.style.opacity = '0.6';

            setTimeout(() => {
                alert('Tasarım talebiniz başarıyla stüdyomuza ulaşmıştır. Sizinle en kısa sürede iletişime geçeceğiz.');
                contactForm.reset();
                btnSubmit.innerHTML = originalText;
                btnSubmit.style.pointerEvents = 'all';
                btnSubmit.style.opacity = '1';
            }, 1000);
        });
    }

    // -------------------------------------------------------------------------
    // 10. MOBILE NAVIGATION
    // -------------------------------------------------------------------------
    mobileMenuBtn.addEventListener('click', () => {
        mainNav.classList.toggle('active');
        mobileMenuBtn.classList.toggle('active');
        
        const spans = mobileMenuBtn.querySelectorAll('span');
        if (mobileMenuBtn.classList.contains('active')) {
            spans[0].style.transform = 'rotate(45deg) translate(5px, 5px)';
            spans[1].style.opacity = '0';
            spans[2].style.transform = 'rotate(-45deg) translate(5px, -5px)';
        } else {
            spans[0].style.transform = 'none';
            spans[1].style.opacity = '1';
            spans[2].style.transform = 'none';
        }
    });

    const navLinks = mainNav.querySelectorAll('.nav-link');
    navLinks.forEach(link => {
        link.addEventListener('click', () => {
            mainNav.classList.remove('active');
            mobileMenuBtn.classList.remove('active');
            mobileMenuBtn.querySelectorAll('span').forEach(s => s.style.transform = 'none');
            mobileMenuBtn.querySelector('span:nth-child(2)').style.opacity = '1';
        });
    });

});

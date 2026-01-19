// --- STAGE 0: CORE VARIABLES ---
let slides = document.querySelectorAll('.slide');
const prevBtn = document.getElementById('prevBtn');
const nextBtn = document.getElementById('nextBtn');
const progressBar = document.getElementById('progress');
const slideNumber = document.getElementById('slideNumber');
const menuBtn = document.getElementById('menuBtn');

let currentSlide = 0;

// --- STAGE 1: NAVIGATION LOGIC ---
function goToSlide(index) {
    if (index >= 0 && index < slides.length) {
        currentSlide = index;
        updateSlides();
    }
}

function updateSlides() {
    slides.forEach((slide, index) => {
        if (index === currentSlide) {
            slide.classList.add('active');
        } else {
            slide.classList.remove('active');
        }
    });

    const progress = ((currentSlide + 1) / slides.length) * 100;
    if (progressBar) progressBar.style.width = `${progress}%`;

    if (slideNumber) {
        slideNumber.textContent = `${currentSlide + 1} / ${slides.length}`;
    }

    if (menuBtn) {
        // Show button if we are past the Curriculum slide (index 3)
        if (currentSlide > 2) {
            menuBtn.classList.add('visible');
        } else {
            menuBtn.classList.remove('visible');
        }
    }
}

// Event Listeners for controls
if (nextBtn) {
    nextBtn.addEventListener('click', () => {
        if (currentSlide < slides.length - 1) {
            currentSlide++;
            updateSlides();
        }
    });
}

if (prevBtn) {
    prevBtn.addEventListener('click', () => {
        if (currentSlide > 0) {
            currentSlide--;
            updateSlides();
        }
    });
}

if (menuBtn) {
    menuBtn.addEventListener('click', () => {
        goToSlide(2); // curriculum slide (slide-4 is at index 2)
    });
}

// Keyboard navigation
document.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') {
        if (currentSlide < slides.length - 1) {
            currentSlide++;
            updateSlides();
        }
    } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
        if (currentSlide > 0) {
            currentSlide--;
            updateSlides();
        }
    }
});

// Touch support
let touchstartX = 0;
let touchendX = 0;

document.addEventListener('touchstart', e => {
    touchstartX = e.changedTouches[0].screenX;
});

document.addEventListener('touchend', e => {
    touchendX = e.changedTouches[0].screenX;
    if (touchendX < touchstartX - 50) {
        if (currentSlide < slides.length - 1) {
            currentSlide++;
            updateSlides();
        }
    } else if (touchendX > touchstartX + 50) {
        if (currentSlide > 0) {
            currentSlide--;
            updateSlides();
        }
    }
});

// Initialize
updateSlides();

// --- STAGE 1.5: MIGRATION HELPER (Extract Data) ---
function extractSlidesData() {
    const slidesArr = document.querySelectorAll('.slide');
    const extractedData = [];

    slidesArr.forEach((slide, index) => {
        const slideData = {
            id: slide.id,
            type: 'standard', // default
            title: '',
            contentHTML: ''
        };

        const contentDiv = slide.querySelector('.content');
        if (!contentDiv) return;

        // Extract Title
        const titleElem = contentDiv.querySelector('.section-title') || contentDiv.querySelector('h1') || contentDiv.querySelector('h2');
        if (titleElem) {
            slideData.title = titleElem.innerText;
        }

        // Determine Type & Content
        if (slide.querySelector('.intro-content') || slide.classList.contains('intro')) {
            slideData.type = 'intro';
            // Custom extraction for intro if needed
        } else if (contentDiv.querySelector('.about-container')) {
            slideData.type = 'bio';
            slideData.contentHTML = contentDiv.querySelector('.about-container').innerHTML.trim();
        } else if (contentDiv.querySelector('.tech-grid')) {
            slideData.type = 'technical';
            // Store the inner HTML of the grid to preserve layout
            slideData.contentHTML = contentDiv.querySelector('.tech-grid').innerHTML.trim();
        } else {
            // Standard slide
            slideData.contentHTML = contentDiv.innerHTML.trim();
        }

        extractedData.push(slideData);
    });

    console.log("--- KOPYALANACAK JSON VERİSİ ---");
    console.log(JSON.stringify(extractedData, null, 4));
    console.log("--- JSON SONU ---");

    // Auto-copy to clipboard just in case
    // navigator.clipboard.writeText(JSON.stringify(extractedData, null, 4));
    // alert("Tüm slayt verileri JSON olarak konsola yazıldı ve panoya kopyalandı! data.js dosyasına yapıştırabilirsiniz.");
}

// Uncomment to run migration once:
// window.addEventListener('load', extractSlidesData);

// --- STAGE 1.6: RENDERER (Future Use) ---
function renderSlidesFromData(data) {
    const container = document.querySelector('.slides');
    if (!container) return;

    // Clear existing HTML only if we are fully switching
    // container.innerHTML = ''; 

    data.forEach((slideData, index) => {
        const section = document.createElement('section');
        section.className = `slide ${index === 0 ? 'active' : ''}`;
        section.id = slideData.id;

        let innerContent = '';

        // Template Logic
        if (slideData.type === 'technical') {
            innerContent = `
                <div class="content technical-slide">
                    <h2 class="section-title">${slideData.title}</h2>
                    <div class="tech-grid">
                        ${slideData.contentHTML}
                    </div>
                </div>`;
        } else {
            // Generic Fallback
            innerContent = `
                <div class="content">
                    ${slideData.contentHTML}
                </div>`;
        }

        section.innerHTML = innerContent;
        // container.appendChild(section); // Uncomment when ready to switch
    });

    // Re-initialize variables
    slides = document.querySelectorAll('.slide');
}

// --- STAGE 2: ADMIN PANEL / SLIDE MANAGER LOGIC ---
const adminOverlay = document.getElementById('adminOverlay');
const openAdminBtn = document.getElementById('openAdminBtn');
const closeAdminBtn = document.getElementById('closeAdminBtn');
const slideList = document.getElementById('slideList');
const applyOrderBtn = document.getElementById('applyOrderBtn');
const copyCodeBtn = document.getElementById('copyCodeBtn');

if (openAdminBtn) {
    openAdminBtn.addEventListener('click', () => {
        populateSlideList();
        adminOverlay.classList.add('open');
    });
}

if (closeAdminBtn) {
    closeAdminBtn.addEventListener('click', () => {
        adminOverlay.classList.remove('open');
    });
}

// Populate Draggable List
function populateSlideList() {
    if (!slideList) return;
    slideList.innerHTML = '';
    const currentSlidesArr = document.querySelectorAll('.slide');

    currentSlidesArr.forEach((slide, index) => {
        const title = slide.querySelector('.section-title')?.textContent ||
            slide.querySelector('h1')?.textContent ||
            slide.querySelector('h2')?.textContent ||
            `Slide ${index + 1}`;

        const listItem = document.createElement('div');
        listItem.className = 'list-item';
        listItem.draggable = true;
        listItem.dataset.originalId = slide.id;

        listItem.innerHTML = `
            <div class="item-num">${index + 1}</div>
            <div class="item-title">${title}</div>
            <button class="delete-slide-btn" title="Slaytı Sil">🗑️</button>
            <div class="item-handle">☰</div>
        `;

        listItem.addEventListener('dragstart', () => listItem.classList.add('dragging'));
        listItem.addEventListener('dragend', () => {
            listItem.classList.remove('dragging');
            updateListNumbers();
        });

        // Delete button handler
        const deleteBtn = listItem.querySelector('.delete-slide-btn');
        deleteBtn.addEventListener('click', (e) => {
            e.stopPropagation(); // Prevent drag events
            const confirmDelete = confirm(`"${title}" slaytını silmek istediğinize emin misiniz?`);
            if (confirmDelete) {
                // Remove from DOM
                const slideToDelete = document.getElementById(listItem.dataset.originalId);
                if (slideToDelete) {
                    slideToDelete.remove();
                }
                // Remove from list
                listItem.remove();
                // Update numbers
                updateListNumbers();
                // Refresh slides reference
                slides = document.querySelectorAll('.slide');
                updateSlides();
            }
        });

        slideList.appendChild(listItem);
    });
}

// Drag & Drop Handler
if (slideList) {
    slideList.addEventListener('dragover', e => {
        e.preventDefault();
        const afterElement = getDragAfterElement(slideList, e.clientY);
        const dragging = document.querySelector('.dragging');
        if (dragging) {
            if (afterElement == null) {
                slideList.appendChild(dragging);
            } else {
                slideList.insertBefore(dragging, afterElement);
            }
        }
    });
}

function getDragAfterElement(container, y) {
    const draggableElements = [...container.querySelectorAll('.list-item:not(.dragging)')];

    return draggableElements.reduce((closest, child) => {
        const box = child.getBoundingClientRect();
        const offset = y - box.top - box.height / 2;
        if (offset < 0 && offset > closest.offset) {
            return { offset: offset, element: child };
        } else {
            return closest;
        }
    }, { offset: Number.NEGATIVE_INFINITY }).element;
}

function updateListNumbers() {
    const items = slideList.querySelectorAll('.item-num');
    items.forEach((item, index) => {
        item.textContent = index + 1;
    });
}

// APPLY: Update DOM Order
if (applyOrderBtn) {
    applyOrderBtn.addEventListener('click', () => {
        const items = [...slideList.querySelectorAll('.list-item')];
        const slidesContainer = document.querySelector('.slides');
        const newSlides = [];

        items.forEach((item, index) => {
            const slide = document.getElementById(item.dataset.originalId);
            if (slide) {
                // We keep the old ID for the mapping, but soon we'll re-index
                newSlides.push(slide);
            }
        });

        // Re-structure DOM
        slidesContainer.innerHTML = '';
        newSlides.forEach((slide, index) => {
            slide.id = `slide-${index + 1}`; // Final re-indexing
            slidesContainer.appendChild(slide);
        });

        // Refresh local references
        slides = document.querySelectorAll('.slide');
        currentSlide = 0; // Better to reset to start for consistency
        updateSlides();

        adminOverlay.classList.remove('open');
        alert('Sıralama başarıyla uygulandı! Kalıcı olması için "Yeni Kodu Kopyala" butonunu kullanıp dosyanızı güncelleyebilirsiniz.');
    });
}

// EXPORT: Copy modified HTML
if (copyCodeBtn) {
    copyCodeBtn.addEventListener('click', () => {
        // Clone doc to clean up
        const exportDoc = document.documentElement.cloneNode(true);
        const overlayInExport = exportDoc.querySelector('#adminOverlay');

        // Ensure admin panel starts closed and empty in the export
        if (overlayInExport) {
            overlayInExport.classList.remove('open');
            const listInExport = overlayInExport.querySelector('.slide-list');
            if (listInExport) listInExport.innerHTML = '';
        }

        const htmlExport = exportDoc.outerHTML;

        navigator.clipboard.writeText(htmlExport).then(() => {
            const originalText = copyCodeBtn.textContent;
            copyCodeBtn.textContent = 'Kopyalandı! ✓';
            copyCodeBtn.style.background = '#27ae60';
            setTimeout(() => {
                copyCodeBtn.textContent = originalText;
                copyCodeBtn.style.background = '';
            }, 2000);
        });
    });
}


import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update the search input
old_input = '<input type="text" id="home-search-input" class="search-input" placeholder="Search for medicines, health products..." onkeydown="if(event.key === \'Enter\'){ window.location.href = \'store.html?search=\' + encodeURIComponent(this.value.trim()); }">'
new_input = '<input type="text" id="home-search-input" class="search-input" placeholder="Search for medicines, health products..." oninput="handleHomeSearch(this.value)">'
html = html.replace(old_input, new_input)

# Update the search icon
old_icon = '<span class="material-icons search-icon-left" onclick="const q=document.getElementById(\'home-search-input\').value.trim(); if(q) window.location.href=\'store.html?search=\'+encodeURIComponent(q);" style="cursor:pointer;">search</span>'
new_icon = '<span class="material-icons search-icon-left">search</span>'
html = html.replace(old_icon, new_icon)

# 2. Wrap main content and insert search results div
main_start = '<main>'
main_replacement = """<main>
            <div id="home-search-results" style="display: none; padding: 20px; padding-bottom: 80px; display: none; flex-direction: column; gap: 16px;"></div>
            <div id="home-normal-content">"""

html = html.replace(main_start, main_replacement)

main_end = '</main>'
main_end_replacement = """            </div>
        </main>"""
html = html.replace(main_end, main_end_replacement)

# Remove the extra display: none I just typed twice in the python script
html = html.replace('display: none; padding: 20px; padding-bottom: 80px; display: none;', 'display: none; padding: 20px; padding-bottom: 80px;')

# 3. Add the JS at the end
js_to_add = """
        // Live Search Logic
        const allHomeProducts = [
            { id: 'm1', title: 'Paracetamol 500 mg tablets - 10 tablets', price: 25.0, originalPrice: 30.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm2', title: 'Paracetamol 650 mg tablets - 10 tablets', price: 35.0, originalPrice: 40.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm3', title: 'Cetirizine 10 mg tablets - 10 tablets', price: 25.0, originalPrice: 30.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm4', title: 'Levocetirizine 5 mg tablets - 10 tablets', price: 55.0, originalPrice: 65.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm5', title: 'Azithromycin 500 mg tablets - 3 tablets', price: 110.0, originalPrice: 130.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm6', title: 'Amoxicillin + Clavulanic Acid tablets - 6 tablets', price: 280.0, originalPrice: 310.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm7', title: 'Pantoprazole 40 mg tablets - 10 tablets', price: 95.0, originalPrice: 110.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm8', title: 'Omeprazole 20 mg capsules - 10 capsules', price: 70.0, originalPrice: 85.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm9', title: 'Fever relief tablets - 15 tablets', price: 40.0, originalPrice: 50.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm10', title: 'Cough syrup - 100 ml', price: 130.0, originalPrice: 150.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm11', title: 'Antacid gel - 170 ml', price: 160.0, originalPrice: 185.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm12', title: 'Digestive enzyme syrup - 200 ml', price: 150.0, originalPrice: 175.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm13', title: 'Domperidone tablets - 10 tablets', price: 65.0, originalPrice: 80.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm14', title: 'Loperamide capsules - 10 capsules', price: 45.0, originalPrice: 55.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm15', title: 'ORS sachet - 1 sachet', price: 25.0, originalPrice: 30.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm16', title: 'Pain relief gel - 30 g', price: 130.0, originalPrice: 150.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm17', title: 'Diclofenac painkiller tablets - 10 tablets', price: 50.0, originalPrice: 60.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm18', title: 'Lubricant eye drops - 10 ml', price: 180.0, originalPrice: 210.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm19', title: 'Nasal saline spray - 100 ml', price: 180.0, originalPrice: 200.0, category: 'medicines', image: 'paracetamol.png' },
            { id: 'm20', title: 'Antiseptic liquid - 100 ml', price: 65.0, originalPrice: 75.0, category: 'medicines', image: 'paracetamol.png' }
        ];

        function handleHomeSearch(query) {
            query = query.trim().toLowerCase();
            const normalContent = document.getElementById('home-normal-content');
            const searchResults = document.getElementById('home-search-results');
            
            if (!query) {
                normalContent.style.display = 'block';
                searchResults.style.display = 'none';
                return;
            }
            
            normalContent.style.display = 'none';
            searchResults.style.display = 'flex';
            
            const matched = allHomeProducts.filter(p => p.title.toLowerCase().includes(query));
            
            if (matched.length === 0) {
                searchResults.innerHTML = `
                    <div style="text-align: center; padding: 40px 20px; color: var(--text-muted);">
                        <span class="material-icons" style="font-size: 48px; color: #e5e7eb; margin-bottom: 16px;">search_off</span>
                        <h3 style="font-size: 16px; margin-bottom: 8px; color: var(--text-main);">No results found</h3>
                        <p style="font-size: 14px;">Try different keywords.</p>
                    </div>
                `;
                return;
            }
            
            searchResults.innerHTML = '<h2 style="font-size: 18px; margin-bottom: 16px; color: var(--text-main);">Search Results</h2>';
            
            // To properly display the cards in index.html, we use the .product-card CSS from index.html
            // which expects a grid, but we can also just reuse the identical structure used in best deals
            const gridContainer = document.createElement('div');
            gridContainer.className = 'products-grid'; // Use the 2-column grid from Best Deals for search results too!
            
            matched.forEach(p => {
                const qty = cart[p.id] ? cart[p.id].qty : 0;
                const card = document.createElement('div');
                card.className = 'product-card';
                card.setAttribute('data-id', p.id);
                // Also add handleCardClick if they tap the card
                card.onclick = (e) => handleCardClick(e, card, p.id, p.title, p.price, p.image);
                
                card.innerHTML = `
                    <div class="product-img-box">
                        <img src="${p.image}" alt="${p.title}">
                    </div>
                    <div class="product-info">
                        <div class="product-title">${p.title}</div>
                        <div class="product-pricing">
                            <span class="product-price">$${p.price.toFixed(2)}</span>
                            <span class="product-original-price">$${p.originalPrice.toFixed(2)}</span>
                        </div>
                        <div class="cart-action-container">
                            <button class="add-to-cart-btn" onclick="addToCart(this, '${p.id}', '${p.title.replace(/'/g, "\\\\'")}', ${p.price}, '${p.image}'); event.stopPropagation();" style="display: ${qty > 0 ? 'none' : 'block'};">Add to Cart</button>
                            <div class="qty-selector ${qty > 0 ? 'active' : ''}" style="display: ${qty > 0 ? 'flex' : 'none'};">
                                <button class="qty-btn minus" onclick="updateQty(this, '${p.id}', -1); event.stopPropagation();">-</button>
                                <span class="qty-value">${qty}</span>
                                <button class="qty-btn plus" onclick="updateQty(this, '${p.id}', 1); event.stopPropagation();">+</button>
                            </div>
                        </div>
                    </div>
                `;
                gridContainer.appendChild(card);
            });
            searchResults.appendChild(gridContainer);
        }
    </script>"""

html = html.replace('</script>', js_to_add + '\n</script>', 1)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

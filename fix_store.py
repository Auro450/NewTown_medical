import re
import json

with open('index.html', 'r', encoding='utf-8') as f:
    index_html = f.read()

# Extract SVGs using simple regex or just find logic
categories = ["Medicines", "Supplements", "Skincare", "Baby Care", "Health Essentials", "Personal Care", "Sexual Health"]
svgs = {}

for cat in categories:
    # Find the comment <!-- CategoryName -->
    comment_idx = index_html.find(f"<!-- {cat} -->")
    if comment_idx == -1:
        print(f"Could not find category {cat}")
        continue
    
    # Find the next <svg> and </svg>
    svg_start = index_html.find("<svg", comment_idx)
    svg_end = index_html.find("</svg>", svg_start) + 6
    
    if svg_start != -1 and svg_end != -1:
        svg_code = index_html[svg_start:svg_end].strip()
        # Scale SVG down to fit sidebar (add width="32" height="26" or viewBox scaling)
        # Actually just putting width="32" height="26" is easy if we replace width="80" height="64"
        svg_code = svg_code.replace('width="80"', 'width="32"').replace('height="64"', 'height="26"')
        svgs[cat] = svg_code

# Read store.html
with open('store.html', 'r', encoding='utf-8') as f:
    store_html = f.read()

# 1. Update JS data
for cat in categories:
    key = cat.lower().replace(' ', '_')
    if cat in svgs:
        # We need to add the svg string into the JS object
        # It currently looks like: { id: 'medicines', name: 'Medicines', icon: 'medication' }
        pattern = f"{{ id: '{key}', name: '{cat}', icon: '[^']+' }}"
        replacement = f"{{ id: '{key}', name: '{cat}', svg: `{svgs[cat]}` }}"
        store_html = re.sub(pattern, replacement, store_html)

# 2. Update renderSidebar JS to use svg
render_sidebar_old = """
                item.innerHTML = `
                    <div class="sidebar-item-icon">
                        <span class="material-icons">${cat.icon}</span>
                    </div>
                    <div class="sidebar-item-text">${cat.name}</div>
                `;
"""
render_sidebar_new = """
                item.innerHTML = `
                    <div class="sidebar-item-icon">
                        ${cat.svg}
                    </div>
                    <div class="sidebar-item-text">${cat.name}</div>
                `;
"""
store_html = store_html.replace(render_sidebar_old, render_sidebar_new)

# 3. Update CSS for product cards to match index
css_to_replace = """
        /* Product Card Styles (Consistent with Homepage Best Deals) */
        .product-card {
            background-color: white;
            border-radius: 16px;
            padding: 12px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.03);
            border: 1px solid #f3f4f6;
            display: flex;
            flex-direction: column;
            position: relative;
        }

        .discount-badge {
            position: absolute;
            top: 12px;
            left: 12px;
            background-color: var(--danger);
            color: white;
            font-size: 10px;
            font-weight: 700;
            padding: 4px 8px;
            border-radius: 8px;
            z-index: 2;
        }

        .product-img-box {
            width: 100%;
            height: 120px;
            background-color: #f8f9fa;
            border-radius: 12px;
            margin-bottom: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            overflow: hidden;
        }

        .product-img-box img {
            max-width: 80%;
            max-height: 80%;
            object-fit: contain;
        }

        .product-info {
            display: flex;
            flex-direction: column;
            flex-grow: 1;
        }

        .product-title {
            font-size: 14px;
            font-weight: 600;
            color: var(--text-main);
            margin-bottom: 6px;
            line-height: 1.3;
            display: -webkit-box;
            -webkit-line-clamp: 2;
            -webkit-box-orient: vertical;
            overflow: hidden;
        }

        .product-pricing {
            display: flex;
            align-items: center;
            gap: 6px;
            margin-bottom: 12px;
            margin-top: auto;
        }

        .product-price {
            font-size: 16px;
            font-weight: 800;
            color: var(--primary-dark);
        }

        .product-original-price {
            font-size: 12px;
            color: var(--text-muted);
            text-decoration: line-through;
        }

        .add-to-cart-btn {
            background-color: var(--primary-light);
            color: var(--primary-dark);
            border: none;
            border-radius: 10px;
            padding: 10px;
            font-size: 14px;
            font-weight: 700;
            cursor: pointer;
            width: 100%;
            transition: all 0.2s;
        }

        .add-to-cart-btn:active {
            transform: scale(0.96);
            background-color: var(--primary-color);
            color: white;
        }

        /* Quantity Control */
        .quantity-control {
            display: none;
            align-items: center;
            justify-content: space-between;
            background-color: var(--primary-color);
            border-radius: 10px;
            padding: 4px;
            width: 100%;
        }

        .qty-btn {
            width: 28px;
            height: 28px;
            border-radius: 8px;
            background-color: rgba(255,255,255,0.2);
            color: white;
            border: none;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
        }

        .qty-value {
            color: white;
            font-weight: 700;
            font-size: 14px;
            width: 30px;
            text-align: center;
        }
"""

new_css = """
        /* Product Card Styles (Consistent with Homepage Best Deals) */
        .product-card {
            background-color: white;
            border-radius: 16px;
            border: 1px solid #f3f4f6;
            overflow: hidden;
            box-shadow: 0 4px 15px rgba(0,0,0,0.03);
            display: flex;
            flex-direction: column;
            position: relative;
        }

        .product-img-box {
            background-color: white;
            height: 140px;
            display: flex;
            align-items: center;
            justify-content: center;
            position: relative;
            padding: 10px;
        }

        .product-img-box img {
            width: 100%;
            height: 100%;
            object-fit: contain;
        }

        .product-info {
            padding: 12px;
            display: flex;
            flex-direction: column;
            gap: 6px;
            flex: 1;
        }

        .product-title {
            font-size: 14px;
            font-weight: 600;
            color: var(--text-main);
            height: 40px;
            display: -webkit-box;
            -webkit-line-clamp: 2;
            -webkit-box-orient: vertical;
            overflow: hidden;
            line-height: 1.4;
        }

        .product-pricing {
            display: flex;
            align-items: baseline;
            gap: 6px;
        }

        .product-price {
            font-size: 16px;
            font-weight: 700;
            color: var(--primary-color);
        }

        .product-original-price {
            font-size: 12px;
            text-decoration: line-through;
            color: var(--text-muted);
        }

        .add-to-cart-btn {
            width: 100%;
            height: 100%;
            background-color: var(--primary-color);
            color: white;
            border: none;
            padding: 0;
            font-size: 14px;
            font-weight: 600;
            border-radius: 8px;
            cursor: pointer;
            transition: background-color 0.2s;
        }

        .add-to-cart-btn:hover {
            background-color: #0d9488;
        }
        
        .cart-action-container {
            height: 36px;
            margin-top: 8px;
        }

        .qty-selector {
            display: none;
            width: 100%;
            height: 100%;
            background-color: #f3f4f6;
            border-radius: 8px;
            align-items: center;
            justify-content: space-between;
            overflow: hidden;
        }

        .qty-selector.active {
            display: flex;
        }

        .qty-btn {
            width: 36px;
            height: 100%;
            border: none;
            background: none;
            font-size: 18px;
            font-weight: bold;
            color: var(--primary-color);
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .qty-btn:hover {
            background-color: #e5e7eb;
        }

        .qty-value {
            font-weight: 600;
            font-size: 14px;
            color: var(--text-main);
        }
"""
store_html = store_html.replace(css_to_replace.strip(), new_css.strip())

# 4. Update product card generation JS
js_old = """
                card.innerHTML = `
                    <div class="discount-badge">${discount}% OFF</div>
                    <div class="product-img-box">
                        <img src="${getPlaceholderSVG('0d9488')}" alt="${p.title}" style="width: 80px; height: 80px; opacity: 0.8;">
                    </div>
                    <div class="product-info">
                        <div class="product-title">${p.title}</div>
                        <div class="product-pricing">
                            <span class="product-price">₹${p.price.toFixed(2)}</span>
                            <span class="product-original-price">₹${p.originalPrice.toFixed(2)}</span>
                        </div>
                        
                        <!-- Add Button -->
                        <button class="add-to-cart-btn" id="add-btn-${p.id}" onclick="addToCart(event, '${p.id}', '${p.title.replace(/'/g, "\\\\'")}', ${p.price}, '${getPlaceholderSVG('0d9488')}')" style="display: ${qty > 0 ? 'none' : 'block'};">
                            ADD
                        </button>
                        
                        <!-- Quantity Controls -->
                        <div class="quantity-control" id="qty-ctrl-${p.id}" style="display: ${qty > 0 ? 'flex' : 'none'};">
                            <button class="qty-btn" onclick="updateQty(event, '${p.id}', -1)">
                                <span class="material-icons" style="font-size: 16px;">remove</span>
                            </button>
                            <span class="qty-value" id="qty-val-${p.id}">${qty}</span>
                            <button class="qty-btn" onclick="updateQty(event, '${p.id}', 1)">
                                <span class="material-icons" style="font-size: 16px;">add</span>
                            </button>
                        </div>
                    </div>
                `;
"""

js_new = """
                let imgSrc = getPlaceholderSVG('0d9488');
                if (currentCategoryId === 'medicines') {
                    imgSrc = 'paracetamol.png';
                }
                
                card.innerHTML = `
                    <div class="product-img-box">
                        <img src="${imgSrc}" alt="${p.title}">
                    </div>
                    <div class="product-info">
                        <div class="product-title">${p.title}</div>
                        <div class="product-pricing">
                            <span class="product-price">$${p.price.toFixed(2)}</span>
                            <span class="product-original-price">$${p.originalPrice.toFixed(2)}</span>
                        </div>
                        <div class="cart-action-container">
                            <button class="add-to-cart-btn" id="add-btn-${p.id}" onclick="addToCart(event, '${p.id}', '${p.title.replace(/'/g, "\\\\'")}', ${p.price}, '${imgSrc}')" style="display: ${qty > 0 ? 'none' : 'block'};">Add to Cart</button>
                            <div class="qty-selector ${qty > 0 ? 'active' : ''}" id="qty-ctrl-${p.id}" style="display: ${qty > 0 ? 'flex' : 'none'};">
                                <button class="qty-btn minus" onclick="updateQty(event, '${p.id}', -1)">-</button>
                                <span class="qty-value" id="qty-val-${p.id}">${qty}</span>
                                <button class="qty-btn plus" onclick="updateQty(event, '${p.id}', 1)">+</button>
                            </div>
                        </div>
                    </div>
                `;
"""
store_html = store_html.replace(js_old.strip(), js_new.strip())

with open('store.html', 'w', encoding='utf-8') as f:
    f.write(store_html)

print("Done updating store.html")

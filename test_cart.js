const fs = require('fs');
const html = fs.readFileSync('shopping_cart.html', 'utf8');

// Extract the JS code
const jsMatch = html.match(/<script>([\s\S]*?)<\/script>/);
const jsCode = jsMatch[1];

// Mock DOM
const jsdom = require("jsdom");
const { JSDOM } = jsdom;
const dom = new JSDOM(html, { runScripts: "dangerously" });

setTimeout(() => {
    try {
        console.log("Initial Addresses Count:", dom.window.addresses.length);
        
        // Simulate open first sheet
        dom.window.toggleAddressSheet(true);
        
        // Simulate open second sheet
        dom.window.toggleAddAddressSheet(true);
        
        // Fill form
        dom.window.document.getElementById('add-name').value = "Test User";
        dom.window.document.getElementById('add-mobile').value = "1234567890";
        
        // Save
        dom.window.saveNewAddress();
        
        console.log("Addresses Count after save:", dom.window.addresses.length);
        
        // Check container
        const container = dom.window.document.getElementById('saved-addresses-container');
        console.log("Child elements in container:", container.children.length);
        console.log("Name in second card:", container.children[1].querySelector('.address-name').textContent);
    } catch (e) {
        console.error(e);
    }
}, 500);


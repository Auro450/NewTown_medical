const fs = require('fs');
const html = fs.readFileSync('shopping_cart.html', 'utf8');

const jsdom = require("jsdom");
const { JSDOM } = jsdom;
const dom = new JSDOM(html, { 
    url: "http://localhost/", 
    runScripts: "dangerously" 
});

setTimeout(() => {
    try {
        const container = dom.window.document.getElementById('saved-addresses-container');
        console.log("Initial Child elements in container:", container.children.length);
        
        // Fill form
        dom.window.document.getElementById('add-name').value = "Test User";
        dom.window.document.getElementById('add-mobile').value = "1234567890";
        
        // Save
        dom.window.saveNewAddress();
        
        // Check container again
        console.log("Child elements in container after save:", container.children.length);
        console.log("Name in second card:", container.children[1].querySelector('.address-name').textContent);
    } catch (e) {
        console.error(e);
    }
}, 500);


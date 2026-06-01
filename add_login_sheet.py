import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# CSS
css = """
        /* Login Bottom Sheet */
        .login-backdrop {
            position: absolute;
            top: 0; left: 0; right: 0; bottom: 0;
            background: rgba(0,0,0,0.5);
            z-index: 1000;
            display: none;
            opacity: 0;
            transition: opacity 0.3s ease;
        }
        .login-backdrop.visible {
            display: block;
            opacity: 1;
        }
        .login-bottom-sheet {
            position: absolute;
            left: 0; right: 0; bottom: -100%;
            background: white;
            border-top-left-radius: 24px;
            border-top-right-radius: 24px;
            padding: 24px;
            z-index: 1001;
            transition: bottom 0.3s ease;
            display: flex;
            flex-direction: column;
            gap: 20px;
        }
        .login-bottom-sheet.open {
            bottom: 0;
        }
        .login-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .login-header h2 {
            font-size: 24px;
            font-weight: 700;
            margin: 0;
        }
        .login-close {
            cursor: pointer;
            color: var(--text-main);
        }
        .login-input-group {
            position: relative;
            margin-top: 10px;
        }
        .login-input-label {
            position: absolute;
            top: -10px;
            left: 12px;
            background: white;
            padding: 0 4px;
            font-size: 12px;
            color: var(--text-muted);
            z-index: 1;
        }
        .login-input-wrapper {
            display: flex;
            align-items: center;
            border: 1px solid #d1d5db;
            border-radius: 8px;
            padding: 0 16px;
            height: 56px;
            transition: border-color 0.2s;
        }
        .login-input-wrapper:focus-within {
            border-color: var(--primary-color);
        }
        .login-prefix {
            font-weight: 500;
            color: var(--text-main);
            margin-right: 8px;
            font-size: 16px;
        }
        .login-input {
            border: none;
            outline: none;
            font-size: 16px;
            flex: 1;
            font-weight: 500;
            background: transparent;
        }
        .login-btn {
            background-color: #f3f4f6;
            color: #9ca3af;
            border: none;
            border-radius: 24px;
            height: 50px;
            font-size: 16px;
            font-weight: 600;
            cursor: not-allowed;
            transition: all 0.2s;
            width: 100%;
            margin-top: 8px;
        }
        .login-btn.active {
            background-color: var(--primary-color);
            color: white;
            cursor: pointer;
        }
        .login-terms {
            font-size: 12px;
            color: var(--text-muted);
            text-align: center;
            margin-top: 8px;
            line-height: 1.5;
        }
        .login-terms a {
            color: var(--text-muted);
            text-decoration: underline;
            font-weight: 500;
        }
    </style>"""
html = html.replace('</style>', css)

# HTML
html_popup = """        </nav>

        <!-- Login Bottom Sheet -->
        <div class="login-backdrop" id="loginBackdrop" onclick="closeLoginSheet()"></div>
        <div class="login-bottom-sheet" id="loginSheet">
            <div class="login-header">
                <h2>Login or Signup</h2>
                <span class="material-icons login-close" onclick="closeLoginSheet()">close</span>
            </div>
            <div class="login-input-group">
                <div class="login-input-label">Enter 10 digit mobile number</div>
                <div class="login-input-wrapper">
                    <span class="login-prefix">+91</span>
                    <input type="tel" class="login-input" id="loginPhoneInput" placeholder="" maxlength="10" oninput="checkLoginInput(this.value)">
                </div>
            </div>
            <button class="login-btn" id="loginGetOtpBtn">Get OTP</button>
            <div class="login-terms">
                By continuing, I agree to the <a href="#">Terms of use</a> & <a href="#">Privacy Policy.</a>
            </div>
        </div>
    </div>"""
html = html.replace('</nav>\n    </div>', html_popup)

# JS
js = """
        // Login Bottom Sheet Logic
        const loginBackdrop = document.getElementById('loginBackdrop');
        const loginSheet = document.getElementById('loginSheet');
        const loginPhoneInput = document.getElementById('loginPhoneInput');
        const loginGetOtpBtn = document.getElementById('loginGetOtpBtn');

        function openLoginSheet() {
            loginBackdrop.style.display = 'block';
            // small delay for transition
            setTimeout(() => {
                loginBackdrop.classList.add('visible');
                loginSheet.classList.add('open');
                loginPhoneInput.focus();
            }, 10);
        }

        function closeLoginSheet() {
            loginBackdrop.classList.remove('visible');
            loginSheet.classList.remove('open');
            setTimeout(() => {
                loginBackdrop.style.display = 'none';
                loginPhoneInput.value = '';
                checkLoginInput('');
            }, 300);
        }

        function checkLoginInput(val) {
            // strip non-digits
            const cleaned = val.replace(/\D/g, '');
            if (cleaned !== val) {
                loginPhoneInput.value = cleaned;
            }
            if (cleaned.length === 10) {
                loginGetOtpBtn.classList.add('active');
            } else {
                loginGetOtpBtn.classList.remove('active');
            }
        }
    </script>"""
html = html.replace('</script>', js, 1)

# Modify Profile nav item
profile_old = """<div class="nav-item">
                <span class="material-icons">person</span>
                <span>Profile</span>
            </div>"""
profile_new = """<div class="nav-item" onclick="openLoginSheet()">
                <span class="material-icons">person</span>
                <span>Profile</span>
            </div>"""
html = html.replace(profile_old, profile_new)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)


// static/js/accounts.js
// 账户相关页面JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // 表单验证
    const forms = document.querySelectorAll('.needs-validation');

    Array.from(forms).forEach(form => {
        form.addEventListener('submit', event => {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }

            form.classList.add('was-validated');
        }, false);
    });

    // 密码强度检查
    const passwordInputs = document.querySelectorAll('input[type="password"]');

    passwordInputs.forEach(input => {
        input.addEventListener('input', function() {
            const password = this.value;
            const strength = checkPasswordStrength(password);

            // 如果有密码强度指示器，更新它
            const strengthIndicator = document.getElementById('password-strength');
            if (strengthIndicator) {
                updatePasswordStrengthIndicator(strength, strengthIndicator);
            }
        });
    });

    // 头像预览
    const avatarInput = document.getElementById('id_avatar');
    if (avatarInput) {
        avatarInput.addEventListener('change', function() {
            const file = this.files[0];
            if (file) {
                const reader = new FileReader();

                reader.onload = function(e) {
                    const preview = document.querySelector('.img-thumbnail');
                    if (preview) {
                        preview.src = e.target.result;
                    }
                };

                reader.readAsDataURL(file);
            }
        });
    }

    // 商户协议模态框
    const termsModal = document.getElementById('termsModal');
    if (termsModal) {
        termsModal.addEventListener('show.bs.modal', function() {
            // 可以在这里加载协议内容
        });
    }
});

// 检查密码强度
function checkPasswordStrength(password) {
    let strength = 0;

    // 长度检查
    if (password.length >= 8) {
        strength += 1;
    }

    // 包含数字
    if (/\d/.test(password)) {
        strength += 1;
    }

    // 包含小写字母
    if (/[a-z]/.test(password)) {
        strength += 1;
    }

    // 包含大写字母
    if (/[A-Z]/.test(password)) {
        strength += 1;
    }

    // 包含特殊字符
    if (/[^A-Za-z0-9]/.test(password)) {
        strength += 1;
    }

    return strength;
}

// 更新密码强度指示器
function updatePasswordStrengthIndicator(strength, indicator) {
    // 清除所有类
    indicator.classList.remove('bg-danger', 'bg-warning', 'bg-info', 'bg-success');

    // 根据强度添加类和文本
    if (strength < 2) {
        indicator.classList.add('bg-danger');
        indicator.textContent = '弱';
    } else if (strength < 3) {
        indicator.classList.add('bg-warning');
        indicator.textContent = '中等';
    } else if (strength < 4) {
        indicator.classList.add('bg-info');
        indicator.textContent = '强';
    } else {
        indicator.classList.add('bg-success');
        indicator.textContent = '非常强';
    }

    // 设置宽度
    indicator.style.width = `${(strength / 5) * 100}%`;
}

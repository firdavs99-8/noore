// --- Ro'yxatdan o'tish ---
document.getElementById('registerForm')?.addEventListener('submit', function(e){
    e.preventDefault();
    const name = this.name.value;
    const nickname = this.nickname.value || name;
    const email = this.email.value;
    const password = this.password.value;

    const users = JSON.parse(localStorage.getItem('users') || '[]');
    if(users.find(u => u.email === email)){
        alert('Email allaqachon mavjud!');
        return;
    }

    users.push({ name, nickname, email, password, cart: [] });
    localStorage.setItem('users', JSON.stringify(users));
    alert('Ro‘yxatdan o‘tish muvaffaqiyatli!');
    window.location.href = 'login.html';
});

// --- Kirish ---
document.getElementById('loginForm')?.addEventListener('submit', function(e){
    e.preventDefault();
    const email = this.email.value;
    const password = this.password.value;

    const users = JSON.parse(localStorage.getItem('users') || '[]');
    const user = users.find(u => u.email === email && u.password === password);
    if(user){
        localStorage.setItem('currentUser', JSON.stringify(user));
        window.location.href = 'index.html';
    } else {
        alert('Email yoki parol xato!');
    }
});

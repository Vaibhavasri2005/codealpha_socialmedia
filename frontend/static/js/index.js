// 🔹 Wait for the DOM to load before attaching event listeners
document.addEventListener('DOMContentLoaded', () => {
  // Attach register handler if the register form exists
  const registerForm = document.getElementById('register-form');
  if (registerForm) {
    registerForm.addEventListener('submit', handleRegister);
  }

  // Attach login handler if the login form exists
  const loginForm = document.getElementById('login-form');
  if (loginForm) {
    loginForm.addEventListener('submit', handleLogin);
  }

  // Optionally load posts if the container exists
  if (document.getElementById('posts-container')) {
    loadPosts();
  }
});


// 🔹 Handle user registration
function handleRegister(e) {
  e.preventDefault();

  const username = document.getElementById('username').value;
  const email    = document.getElementById('email').value;
  const password = document.getElementById('password').value;

  fetch('/api/register/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({ username, email, password })
  })
    .then(res => res.json())
    .then(data => {
      if (data.message) {
        alert(data.message);
        window.location.href = '/login/';
      } else {
        alert('Error: ' + (data.error || 'Unknown error'));
      }
    })
    .catch(err => {
      console.error('Register error:', err);
      alert('Something went wrong while registering.');
    });
}


// 🔹 Handle user login
function handleLogin(e) {
  e.preventDefault();

  const username = document.getElementById('username').value;
  const password = document.getElementById('password').value;

  fetch('/api/login/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({ username, password })
  })
    .then(res => res.json())
    .then(data => {
      if (data.message) {
        alert(data.message);
        window.location.href = '/profile/';
      } else {
        alert('Error: ' + (data.error || 'Unknown error'));
      }
    })
    .catch(err => {
      console.error('Login error:', err);
      alert('Something went wrong while logging in.');
    });
}


// 🔹 Load posts and render them
function loadPosts() {
  fetch('/api/get-posts/?username=someuser') // Update "someuser" dynamically if needed
    .then(response => {
      if (!response.ok) {
        throw new Error('Failed to fetch posts');
      }
      return response.json();
    })
    .then(data => {
      const posts = data.posts || [];
      const container = document.getElementById('posts-container');
      container.innerHTML = posts.map(post => `
        <div class="post">
          <p>${post.content}</p>
          <small>${post.created_at}</small>
        </div>
      `).join('');
    })
    .catch(error => {
      console.error('Error fetching posts:', error);
      const container = document.getElementById('posts-container');
      if (container) {
        container.innerText = 'Failed to load posts.';
      }
    });
}

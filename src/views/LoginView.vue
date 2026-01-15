<template>
  <div class="login-wrapper">
    <div class="login-card">
      <h1 class="login-title">Log In</h1>
      <LoginForm ref="loginForm" @login="handleLogin" />
      <p v-if="error" class="error">{{ error }}</p>
    </div>
  </div>
</template>

<script>
import LoginForm from '../components/LoginForm.vue'

export default {
  name: 'LoginView',
  components: { LoginForm },
  data() {
    return {
      error: '',
    }
  },

  methods: {
    handleLogin(credentials) {
      const validUsername = 'admin'
      const validPassword = 'abcdef'

      if (credentials.username === validUsername && credentials.password === validPassword) {
        this.error = ''
        this.$router.push('/homepage')
      } else {
        this.error = 'Login failed, please try again!'
        this.$refs.loginForm.resetForm()
      }
    },
  },
}
</script>

<style scoped>
.login-wrapper {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
  width: 100vw;
  background: linear-gradient(
    -45deg,
    red,
    orange,
    yellow,
    green,
    lightblue,
    rgb(243, 0, 101),
    purple
  );
  background-size: 400% 400%;
  animation: gradientBG 15s ease infinite;
}

@keyframes gradientBG {
  0% {
    background-position: 0% 50%;
  }
  50% {
    background-position: 100% 50%;
  }
  100% {
    background-position: 0% 50%;
  }
}

.login-card {
  padding: 2.5rem 3rem;
  border-radius: 16px;
  background: rgba(255, 255, 255, 0.2);
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.3);
  max-width: 400px;
  width: 100%;
  text-align: center;
  backdrop-filter: blur(15px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  color: #fff;
}

.login-title {
  font-size: 2rem;
  margin-bottom: 1.5rem;
  color: #fff;
}

.error {
  color: #ffb3b3;
  margin-top: 1rem;
  font-size: 0.9rem;
}
</style>

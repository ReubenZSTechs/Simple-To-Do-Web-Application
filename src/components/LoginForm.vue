<template>
  <form class="login-form" @submit.prevent="handleSubmit">
    <input v-model="username" type="text" placeholder="Username" class="login-input" />
    <input v-model="password" type="password" placeholder="Password" class="login-input" />
    <button type="submit" class="login-button">Log in</button>
    <p v-if="localError" class="error">{{ localError }}</p>
  </form>
</template>

<script>
export default {
  name: 'LoginForm',
  data() {
    return {
      username: '',
      password: '',
      localError: '',
    }
  },

  methods: {
    handleSubmit() {
      if (!this.username || !this.password) {
        this.localError = 'Username dan password tidak boleh kosong.'
        return
      }

      this.localError = ''

      // Emit the credentials to the LoginView
      this.$emit('login', {
        username: this.username,
        password: this.password,
      })
    },

    resetForm() {
      this.username = ''
      this.password = ''
    },
  },
}
</script>

<style scoped>
.login-form {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.login-input {
  padding: 0.5rem 0;
  border: none;
  border-bottom: 2px solid #ccc;
  background: transparent;
  font-size: 1rem;
  color: #fff;
  width: 100%;
  margin-bottom: 1.5rem;
  transition: border-color 0.3s ease;
}

.login-input:focus {
  border-bottom-color: #9b59b6;
  outline: none;
}

.login-button {
  padding: 0.75rem 2rem;
  border: none;
  border-radius: 999px;
  font-weight: bold;
  cursor: pointer;
  font-size: 1rem;
  background-color: white;
  color: black;
}

.login-button:hover {
  background-color: #197ddb;
  color: white;
}

.error {
  color: #ffb3b3;
  margin-top: -1rem;
  font-size: 0.9rem;
}
</style>

<template>
  <div class="task-form-wrapper">
    <form class="task-form" @submit.prevent="handleSubmit">
      <h2>Buat Tugas Baru</h2>

      <label for="day">Hari Deadline:</label>
      <select id="day" v-model="form.day" required>
        <option value="">-- Pilih Hari --</option>
        <option v-for="day in days" :key="day" :value="day">{{ capitalize(day) }}</option>
      </select>

      <label for="title">Judul Tugas:</label>
      <input type="text" id="title" v-model="form.title" required />

      <label for="description">Deskripsi:</label>
      <textarea id="description" v-model="form.description" rows="4" required></textarea>

      <label>Kategori:</label>
      <div class="category-options">
        <label
          ><input type="radio" v-model="form.category" value="important" required />
          Important</label
        >
        <label><input type="radio" v-model="form.category" value="urgent" /> Urgent</label>
        <label><input type="radio" v-model="form.category" value="regular" /> Regular</label>
      </div>

      <div class="form-buttons">
        <button type="submit" class="submit-btn">Submit</button>
        <button type="button" class="cancel-btn" @click="$emit('cancel')">Cancel</button>
      </div>
    </form>
  </div>
</template>

<script>
export default {
  name: 'TaskForm',
  props: ['prefillDay'],
  data() {
    const queryDay = this.$route.query.day || ''
    return {
      form: {
        day: this.prefillDay || queryDay,
        title: '',
        description: '',
        category: '',
      },
      days: ['senin', 'selasa', 'rabu', 'kamis', 'jumat', 'sabtu', 'minggu'],
    }
  },

  methods: {
    handleSubmit() {
      this.$emit('submit-task', {
        tanggal: this.form.day,
        task_name: this.form.title,
        description: this.form.description,
        type: this.form.category,
      })
      this.form = { day: '', title: '', description: '', category: '' }
    },
    capitalize(word) {
      return word.charAt(0).toUpperCase() + word.slice(1)
    },
  },
}
</script>

<style scoped>
.task-form-wrapper {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background-color: black;
}
.task-form {
  color: #fff;
  padding: 2rem;
  border-radius: 12px;
  max-width: 500px;
  width: 90%;
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.3);
  backdrop-filter: blur(15px);
  background: rgba(255, 255, 255, 0.2);
  border: 1px solid rgba(255, 255, 255, 0.1);
}
.task-form h2 {
  margin-bottom: 1rem;
}
.task-form label {
  display: block;
  margin: 0.75rem 0 0.25rem;
  font-weight: bold;
}
.task-form input[type='text'],
.task-form select,
.task-form textarea {
  width: 100%;
  padding: 0.5rem;
  border-radius: 6px;
  margin-bottom: 0.75rem;
}
.category-options {
  display: flex;
  gap: 1rem;
  margin-bottom: 1rem;
}
.form-buttons {
  display: flex;
  gap: 1rem;
  justify-content: flex-end;
}
.submit-btn,
.cancel-btn {
  background-color: #fff;
  border: none;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  cursor: pointer;
  font-weight: bold;
}
.submit-btn:hover,
.cancel-btn:hover {
  background-color: #e204ff;
  color: #fff;
}
</style>

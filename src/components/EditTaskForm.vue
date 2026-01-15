<template>
  <div class="task-form-wrapper">
    <form class="task-form" @submit.prevent="submitEdit">
      <h2>Edit Tugas</h2>

      <label for="day">Hari Deadline:</label>
      <select id="day" v-model="form.tanggal" required>
        <option value="">-- Pilih Hari --</option>
        <option v-for="day in days" :key="day" :value="day">{{ capitalize(day) }}</option>
      </select>

      <label for="title">Judul Tugas:</label>
      <input type="text" id="title" v-model="form.task_name" required />

      <label for="description">Deskripsi:</label>
      <textarea id="description" v-model="form.description" rows="4" required></textarea>

      <label>Kategori:</label>
      <div class="category-options">
        <label
          ><input type="radio" v-model="form.type" value="Important" required /> Important</label
        >
        <label><input type="radio" v-model="form.type" value="Urgent" /> Urgent</label>
        <label><input type="radio" v-model="form.type" value="Regular" /> Regular</label>
      </div>

      <div class="form-buttons">
        <button type="submit" class="submit-btn">Update</button>
        <button type="button" class="cancel-btn" @click="$emit('cancel')">Cancel</button>
      </div>
    </form>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'EditTaskForm',
  props: {
    task: {
      type: Object,
      required: true,
    },
  },
  data() {
    return {
      form: {
        id: null,
        tanggal: '',
        task_name: '',
        description: '',
        type: '',
      },
      days: ['senin', 'selasa', 'rabu', 'kamis', 'jumat', 'sabtu', 'minggu'],
    }
  },
  watch: {
    task: {
      immediate: true,
      handler(newTask) {
        if (newTask) {
          this.form = { ...newTask } // Or assign fields individually
        }
      },
    },
  },
  methods: {
    submitEdit() {
      axios
        .post(`http://localhost:5050/edit-task/${this.form.id}`, this.form)
        .then(() => {
          this.$emit('update-task')
        })
        .catch((error) => {
          alert(error.response.data.message || 'Update failed')
          console.error('Edit failed:', error)
        })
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

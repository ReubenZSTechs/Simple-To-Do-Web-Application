<template>
  <div>
    <TaskForm @submit-task="addTask" @cancel="closeForm" v-if="showForm" />
    <button v-else @click="showForm = true">Buat Tugas Baru</button>
  </div>
</template>

<script>
import TaskForm from '../components/TaskForm.vue'
import axios from 'axios'

export default {
  name: 'AddTaskView',
  components: { TaskForm },
  data() {
    return {
      showForm: true,
    }
  },
  methods: {
    addTask: function (task) {
      axios
        .post('http://localhost:5050/add-task', task)
        .then(
          function () {
            alert('Tugas berhasil ditambahkan!')
            this.$router.push('/homepage')
          }.bind(this),
        )
        .catch(function (err) {
          console.error('Gagal menambahkan tugas:', err)
          alert('Terjadi kesalahan, coba lagi nanti')
        })
    },
    closeForm: function () {
      // Redirect back to the homepage when the form is closed
      this.$router.push('/homepage')
    },
  },
}
</script>

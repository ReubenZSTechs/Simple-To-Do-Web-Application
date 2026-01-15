<template>
  <div v-if="task">
    <EditTaskForm :task="task" @update-task="handleUpdate" @cancel="cancelEdit" />
  </div>
  <div v-else>
    <p style="color: white; text-align: center">Loading...</p>
  </div>
</template>

<script>
import EditTaskForm from '@/components/EditTaskForm.vue'
import axios from 'axios'

export default {
  name: 'EditTaskView',
  components: {
    EditTaskForm,
  },
  data() {
    return {
      task: null,
    }
  },
  methods: {
    fetchTask() {
      const taskId = this.$route.params.taskId
      axios
        .get('http://localhost:5050/get-task-by-id', {
          params: { task_id: taskId },
        })
        .then((response) => {
          this.task = response.data
        })
        .catch((error) => {
          console.error('Error fetching task by ID:', error)
        })
    },
    handleUpdate() {
      this.$router.push('/homepage')
    },
    cancelEdit() {
      this.$router.push('/homepage')
    },
  },
  created() {
    this.fetchTask()
  },
}
</script>

<template>
  <table class="task-table">
    <thead>
      <tr>
        <th>Senin</th>
        <th>Selasa</th>
        <th>Rabu</th>
        <th>Kamis</th>
        <th>Jumat</th>
        <th>Sabtu</th>
        <th>Minggu</th>
      </tr>
    </thead>

    <tbody>
      <tr id="task-row">
        <td v-for="day in days" :key="day">
          <div class="task-container">
            <div
              v-for="task in filteredTasksByDay(day)"
              :key="task.id"
              class="task"
              :style="getTaskStyle(task.type)"
            >
              <p class="task-title">
                <strong>{{ task.task_name }}</strong>
              </p>
              <p class="task-description">{{ task.description }}</p>
              <p class="time-last-updated">Last updated/ added on {{ task.last_updated }}</p>
              <br />
              <hr />
              <p class="task-type" :class="task.type">{{ task.type }}</p>

              <div class="task-actions">
                <template v-if="task.status === 'Active'">
                  <input
                    type="checkbox"
                    :id="'checkbox-' + task.id"
                    @change="markTaskAsDone(task.id)"
                    title="Mark as done"
                  />
                  <button @click="editTask(task.id)" class="edit-button">Edit</button>
                  <button @click="deleteTask(task.id)" class="delete-button">Delete</button>
                </template>
                <template v-else>
                  <span class="done-label">✅ Done!</span>
                </template>
              </div>
            </div>

            <div class="button-container">
              <button class="add-task" @click="goToAddTask(day)">➕ Add Task</button>
            </div>
          </div>
        </td>
      </tr>
    </tbody>
  </table>
</template>

<script>
import axios from 'axios'

export default {
  name: 'TaskTable',
  props: {
    filters: Object,
  },
  data() {
    return {
      tasks: [],
      days: ['senin', 'selasa', 'rabu', 'kamis', 'jumat', 'sabtu', 'minggu'],
    }
  },

  methods: {
    fetchTasks: function () {
      axios
        .get('http://localhost:5050/get-tasks')
        .then((response) => {
          this.tasks = response.data
        })
        .catch((error) => {
          console.error('Error fetching tasks:', error)
        })
    },

    filteredTasksByDay: function (day) {
      let filteredTasks = this.tasks.filter(
        (task) => task.tanggal.toLowerCase() === day.toLowerCase(),
      )

      if (this.filters.all) {
        return filteredTasks
      } else {
        return filteredTasks.filter((task) => {
          if (this.filters.important && task.type === 'Important') return true
          if (this.filters.urgent && task.type === 'Urgent') return true
          if (this.filters.regular && task.type === 'Regular') return true
          return false
        })
      }
    },

    deleteTask: function (taskId) {
      axios
        .post('http://localhost:5050/remove-task', { task_id: taskId })
        .then(() => this.fetchTasks())
        .catch((error) => console.error('Error deleting task:', error))
    },

    editTask: function (taskId) {
      this.$router.push(`/edit-task/${taskId}`)
    },

    goToAddTask(day) {
      this.$router.push({ path: '/add-task', query: { day } })
    },

    markTaskAsDone: function (taskId) {
      axios
        .post('http://localhost:5050/mark-done', { task_id: taskId })
        .then(() => this.fetchTasks())
        .catch((error) => console.error('Error marking task as done:', error))
    },

    getTaskStyle: function (type) {
      if (type === 'Important') return { border: '2px solid red' }
      if (type === 'Urgent') return { border: '2px solid yellow' }
      if (type === 'Regular') return { border: '2px solid green' }
      return {}
    },
  },

  mounted: function () {
    this.fetchTasks()
  },
}
</script>

<style scoped>
.done-label {
  font-weight: bold;
  color: #2ecc71;
}

.task-table {
  width: 100%;
  border-collapse: separate;
  border-spacing: 1rem 0.5rem;
  table-layout: fixed;
  background-color: #000;
}

.task-table th {
  text-align: center;
  font-size: 1.2rem;
  padding: 0.75rem;
  border-bottom: 2px solid #555;
}

.task-table td {
  vertical-align: top;
  text-align: center;
}

.task {
  background-color: #2c2c2c;
  padding: 1rem;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
  margin-bottom: 0.75rem;
}

.task-title {
  text-align: left;
  font-weight: bold;
  margin-bottom: 0.5rem;
}

.task-description {
  text-align: justify;
  margin-bottom: 0.5rem;
}

.task-type {
  text-align: center;
  font-weight: bold;
  color: white;
  font-style: italic;
}

.task-actions {
  display: flex;
  justify-content: center;
  gap: 1rem;
  margin-top: 1rem;
}

.time-last-updated {
  font-style: italic;
}

.add-task {
  background-color: transparent;
  color: #9b59b6;
  border: 2px dashed #9b59b6;
  border-radius: 8px;
  padding: 0.5rem 1rem;
  cursor: pointer;
  font-weight: bold;
  transition:
    background-color 0.3s,
    color 0.3s;
}

.add-task:hover {
  background-color: #9b59b6;
  color: white;
}

.button-container {
  margin-top: 1rem;
}

.edit-button,
.delete-button {
  background-color: transparent;
  color: #fff;
  border: 2px #9b59b6 solid;
  border-radius: 8px;
  padding: 0.5rem 1rem;
  cursor: pointer;
  font-weight: bold;
  transition:
    background-color 0.3s,
    color 0.3s;
}

.edit-button:hover {
  background-color: #9b59b6;
  color: white;
}

.delete-button {
  background-color: red;
  border: 2px solid red;
}

.delete-button:hover {
  background-color: darkred;
}
</style>

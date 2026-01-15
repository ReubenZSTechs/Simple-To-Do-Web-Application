import { createRouter, createWebHistory } from 'vue-router'
import LoginView from '@/views/LoginView.vue'
import HomepageView from '@/views/HomepageView.vue'
import AddTaskView from '@/views/AddTaskView.vue'
import EditTaskView from '@/views/EditTaskView.vue'

const routes = [
  {
    path: '/',
    name: 'login',
    component: LoginView,
  },
  {
    path: '/homepage',
    name: 'homepage',
    component: HomepageView,
  },
  {
    path: '/add-task',
    name: 'add-task',
    component: AddTaskView,
  },
  {
    path: '/edit-task/:taskId',
    name: 'edit-task',
    component: EditTaskView,
    props: true,
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router

import { createRouter,createWebHistory } from "vue-router";
import HomePage from "./views/HomePage.vue";
import LoginPage from "./views/LoginPage.vue";
import SignupPage from "./views/SignupPage.vue";
import AddTodo from "./views/AddTodo.vue";
import TodoList from "./views/TodoList.vue";
import EditTodo from "./views/EditTodo.vue";

const routes = [
    {
        name: "HomePage",
        path: '/',
        component: HomePage
    },
    {
        name: "Login",
        path: '/login',
        component: LoginPage
    },
    {
        name: "Signup",
        path: '/signup',
        component: SignupPage
    },
    {
        name: "AddTodo",
        path: '/add-todo',
        component: AddTodo
    },
    {
        name: "TodoList",
        path: '/todo-list',
        component: TodoList
    },
    {
        name: "EditTodo",
        path: '/edit-todo/:id',
        component: EditTodo
    }
]


export default createRouter({
    history: createWebHistory(),
    routes,
})
<template>
<nav class="navbar">
    <div class="navbar__logo">Todo <span>App</span></div>
    <ul class="navbar__links">
        <li>
            <router-link to="/add-todo">Add Todo</router-link>
        </li>
        <li>
            <router-link to="/todo-list">Todo List</router-link>
        </li>
        <li>
            <router-link to="/login">Login</router-link>
        </li>
 
    </ul>
</nav>
</template>

<script>
export default {};
</script>

<style lang="scss" scoped>
.navbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: $secondary-color;
    padding: 16px 32px;
    color: #fff;

    &__logo {
        font-size: 24px;
        font-weight: bold;

        span {
            color: $primary-color;
        }
    }

    &__links {
        list-style-type: none;
        display: flex;
        gap: 24px;

        a {
            color: #fff;
            font-weight: 500;

            &:hover {
                color: $primary-color;
            }
        }
    }

}
</style>

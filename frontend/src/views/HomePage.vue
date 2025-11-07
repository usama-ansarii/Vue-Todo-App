<template>
  <div class="home">
    <div class="home__content">
      <h1 class="home__title">Welcome to Todo App</h1>
      <p class="home__subtitle">
        Manage your daily tasks with ease and stay productive every day.
      </p>

      <router-link to="/signup">
        <button class="home__cta">Get Started</button>
      </router-link>
    </div>
  </div>
</template>

<script>
export default {
  name: "HomePage",
};
</script>

<style lang="scss" scoped>
.home {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 90vh;
  background: $background-color;
  color: #fff;
  text-align: center;
  padding: 2rem;

  &__content {
    max-width: 520px;
    background: rgba(255, 255, 255, 0.05);
    padding: 50px 40px;
    border-radius: 12px;
  }

  &__title {
    font-size: 2.4rem;
    font-weight: 700;
    margin-bottom: 1rem;
    color: $primary-color;
  }

  &__subtitle {
    font-size: 1.1rem;
    margin-bottom: 2rem;
    line-height: 1.6;
    color: #ccc;
  }

  &__cta {
    padding: 13px 32px;
    border: none;
    border-radius: $border-radius;
    background: $primary-color;
    color: white;
    font-weight: bold;
    font-size: 1rem;
    cursor: pointer;
    transition: $transition;

    &:hover {
      background: darken($primary-color, 5%);
      transform: translateY(-2px);
      box-shadow: 0 6px 15px rgba(0, 0, 0, 0.3);
    }
  }
}
</style>

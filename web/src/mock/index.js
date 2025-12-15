import Mock from 'mockjs'

Mock.setup({ timeout: '200-600' })

Mock.mock('/api/user', 'get', {
  code: 0,
  data: {
    'id|1-1000': 1,
    name: '@name',
    age: '@integer(18,60)'
  }
})

import menu from '@/config/menu'

export function isAuth(tableName, key) {
  let role = localStorage.getItem('UserTableName') || 'users'
  let menus = menu.list()
  for (let item of menus) {
    if (item.tableName === role) {
      for (let menu of item.frontMenu) {
        for (let child of menu.child) {
          if (tableName === child.tableName) {
            return child.buttons.join(',').indexOf(key) !== -1 || false
          }
        }
      }
    }
  }
  return false
}

export function isBackAuth(tableName, key) {
  let role = localStorage.getItem('UserTableName') || 'users'
  let menus = menu.list()
  for (let item of menus) {
    if (item.tableName === role) {
      for (let menu of item.backMenu) {
        for (let child of menu.child) {
          if (tableName === child.tableName) {
            return child.buttons.join(',').indexOf(key) !== -1 || false
          }
        }
      }
    }
  }
  return false
}

/**
 * 获取当前时间（yyyy-MM-dd hh:mm:ss）
 */
export function getCurDateTime() {
  const now = new Date()
  const year = now.getFullYear()
  const month = String(now.getMonth() + 1).padStart(2, '0')
  const day = String(now.getDate()).padStart(2, '0')
  const hour = String(now.getHours()).padStart(2, '0')
  const minute = String(now.getMinutes()).padStart(2, '0')
  const second = String(now.getSeconds()).padStart(2, '0')
  return `${year}-${month}-${day} ${hour}:${minute}:${second}`
}

/**
 * 获取当前日期（yyyy-MM-dd）
 */
export function getCurDate() {
  const now = new Date()
  const year = now.getFullYear()
  const month = String(now.getMonth() + 1).padStart(2, '0')
  const day = String(now.getDate()).padStart(2, '0')
  return `${year}-${month}-${day}`
}

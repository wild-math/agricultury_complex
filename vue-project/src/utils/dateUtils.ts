export function getCurrentUTCDate(): string {
  const now = new Date()
  return now.toISOString().slice(0, 10) // YYYY-MM-DD
}

export function getCurrentWeekday(): string {
  const now = new Date()
  const daysRu = ['Воскресенье', 'Понедельник', 'Вторник', 'Среда', 'Четверг', 'Пятница', 'Суббота']
  const daysShort = ['Вс', 'Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб']
  const dayIndex = now.getUTCDay()
  return daysShort[dayIndex]
}

import { readIssues, title } from '../../tools/editions.mjs'
export default {
  watch: ['../../data/daily/*.json'],
  load() {
    const issues = readIssues()
    return { latest:issues[0], dates:issues.map(i => ({date:i.date, title:title(i)})) }
  }
}

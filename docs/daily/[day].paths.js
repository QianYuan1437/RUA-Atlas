import { readIssues } from '../../tools/editions.mjs'
export default { paths: () => readIssues().map(issue => ({params:{ day:issue.date, issue }})) }

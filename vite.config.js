import {createHash} from 'crypto'; import fs from 'fs'
const h=createHash('sha256');for(const f of fs.readdirSync('public/cities').sort())h.update(fs.readFileSync('public/cities/'+f))
export default {define:{CITY_FILES:JSON.stringify(h.digest('hex').slice(0,10))}}

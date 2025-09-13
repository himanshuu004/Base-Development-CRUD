const mongoose = require('mongoose');

main().then(()=>{
    console.log("db Connected");
})
.catch(err => console.log(err));

async function main() {
  await mongoose.connect('mongodb://127.0.0.1:27017/test');
}


//Creating Schema
const userSchema = new mongoose.Schema({
    name: String,
    email: String,
    age: Number,
});


//Creating Collections
const User = mongoose.model("User",userSchema);

//Creating Documents
const User1 = new User({
    name: "Himanshu Rawat",
    email:"himanshu123@gmail.com",
    age:23,
})

User1.save();
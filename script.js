
function createPost() {
    let content = document.getElementById("postContent").value;

    if (content.trim() === "") {
        alert("Please write something!");
        return;
    }

    let post = document.createElement("div");

    post.style.background = "#f0f2f5";
    post.style.padding = "15px";
    post.style.marginTop = "15px";
    post.style.borderRadius = "8px";

    post.innerHTML = `
        <p>${content}</p>
        <br>
        <button onclick="likePost(this)">Like</button>
        <span> 0 Likes</span>
    `;

    document.getElementById("posts").prepend(post);

    document.getElementById("postContent").value = "";
}

function likePost(button) {
    let likes = button.nextElementSibling;
    let count = Number(likes.innerText.split(" ")[0]);

    likes.innerText = (count + 1) + " Likes";
}

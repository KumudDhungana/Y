function togglePostBox() {
    const box = document.getElementById('postBox');
    if (box.style.display === 'none') {
        box.style.display = 'block';
    } else {
        box.style.display = 'none';
    }
}


function toggleCommentForm(postId) {
    const box = document.getElementById(`comment-area-${postId}`);
    if (box.style.display === 'none' || box.style.display === '') {
        box.style.display = 'block';
    } else {
        box.style.display = 'none';
    }
}


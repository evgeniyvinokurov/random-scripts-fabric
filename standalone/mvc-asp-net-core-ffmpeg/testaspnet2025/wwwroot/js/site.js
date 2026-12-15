var doAjaxPost = function(url, cb) {
    var xhttp = new XMLHttpRequest();
    xhttp.onreadystatechange = function () {
        if (this.readyState == 4 && this.status == 200) {
            let data = JSON.parse(this.response);
            cb(data);
        }
    }
    xhttp.open("POST", url, true);
    xhttp.send({})
}


document.addEventListener("DOMContentLoaded", () => {
    let make = document.querySelector(".make");
    let mix = document.querySelector(".mix");

    make.addEventListener("click", function () {
        doAjaxPost("/Home/Make/", function () {
            location.reload();
        })
    })

    mix.addEventListener("click", function () {
        doAjaxPost("/Home/Mix/", function () {
            location.reload();
        })
    })
});
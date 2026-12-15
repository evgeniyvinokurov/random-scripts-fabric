let AjaxService = {
    doAjaxPost: function(url, data, cb){
      var xhttp = new XMLHttpRequest();
      xhttp.onreadystatechange = function() {
        if (this.readyState == 4 && this.status == 200) {
          let data = JSON.parse(this.response);
          cb(data);
        }
      }
      xhttp.open("POST", url, true);
      xhttp.send(data);
    }
}

let Utils = {
    isElementInView: function (element) {
        let elClientRect = element.getBoundingClientRect();

        let pageTop = document.querySelector("#feed").offsetTop;
        let pageBottom = document.querySelector("#feed").offsetHeight;
        let elementTop = elClientRect.y
        let elementBottom = elementTop + element.offsetHeight

        return (pageTop < elementTop) && (pageBottom > elementBottom);
        
    }
};


document.addEventListener("DOMContentLoaded", (event) => {
    const feed = document.getElementById('feed');
    const counted = document.getElementById('counted');
    let postsall = document.querySelectorAll("#feed p");
    let countedpostsall = document.querySelectorAll("#counted p");
    posts = [];
    countedposts = [];

    let removeChar = function(e){
      selfp = this;

      let id = this.id
      let fdata = {id: id}

      AjaxService.doAjaxPost("/char/remove/", JSON.stringify(fdata), function(data){
        if (data["status"] == "ok") {
          selfp.remove();
        }           
      })
    }

    let addChar = function(obj, id){
      let p = document.createElement("p");
      p.addEventListener("click", removeChar);
      p.setAttribute("id", id);
      p.innerHTML = obj["1st"]
      counted.appendChild(p);    
      countedposts.push(obj["1st"]);   
    }
    
    Array.prototype.forEach.call(postsall,  function(elemp){ 
      elem = {}
      elem.el = elemp; 
      elem.timer = false;
      posts.push(elem);
    });    

    Array.prototype.forEach.call(countedpostsall,  function(elemp){ 
      countedposts.push(elemp.innerHTML);
      elemp.onclick = removeChar;
    });

    let lastScrollTop = 0;
    feed.onscroll = (e)=>{

        for (let i=0;i<posts.length; i++){
          let isElementInView = Utils.isElementInView(posts[i].el);
    
          if (isElementInView) {
              if (!posts[i]["timer"]){
                posts[i]["timer"] = setInterval(function(){                  
                  posts[i].el.setAttribute("time", posts[i].el.getAttribute("time")*1 + 10);                  
                }, 10)
              }
          } else {
              if (!!posts[i]["timer"]) {
                clearInterval(posts[i]["timer"]);
                posts[i]["timer"] = false

                let fdata = {};
                fdata["time"] = posts[i].el.getAttribute("time");
                fdata["id"] = posts[i].el.getAttribute("id");
    
                AjaxService.doAjaxPost("/post/set/", JSON.stringify(fdata), function(data){
                  if (data.status == "ok") {
                    console.log("TIMED");
                  }  
                })
              }
          }
        };

        if (feed.scrollTop < lastScrollTop){
            // upscroll 
            return;
        } 
        lastScrollTop = feed.scrollTop <= 0 ? 0 : feed.scrollTop;
        if (feed.scrollTop + feed.offsetHeight >= feed.scrollHeight ){
          AjaxService.doAjaxPost("/post/get/", {}, function(data){   
              let p = document.createElement("p");
              p.setAttribute("id", data.post.id);
              p.setAttribute("time", data.post.time);
              p.innerHTML = data.post.text
              feed.appendChild(p);
              posts.push({el: p});   
              
              if (!!data["check"]) {
                let objs = data["check"];
                if (objs.length > 0){
                  counted.innerHTML = "";

                  for(let obj of objs) {
                    if (countedposts.indexOf(obj["1st"]) == -1){
                      addChar(obj, obj["id"]);           
                    }        
                  }      
                }
              }          
          })      
        }
      }

})
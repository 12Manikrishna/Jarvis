$(document).ready(function () {
    $('.text').textillate({
        loop: true,
        speed:1500,
        sync:true,
        in:{
            effect:"bounceIn",
        },
        out:{
            effect:"bounceOut",
        }
    })
     $('.siri-message').textillate({
        loop: true,
        speed:1500,
        sync:true,
        in:{
            effect:"fadeInUp",
            sync:true,
        },
        out:{
            effect:"fadeOutUp",
            sync:true,
        }
    })
    
    var siriWave = new SiriWave({
        container: document.getElementById("siri-container"),
        width: 600,
        height: 200,
        style: "ios9",
        speed: 0.30,
        amplitude: 1,
        autostart: true,
        wavecolor: "#00bcd4",
        waveOffset:0,
        rippleffect: true,
        rippleColor: "#00bcd4",
    });
    $("#MicBtn").click(function () { 
        eel.play_assistant_sound();
        $("#Oval").attr("hidden",true);
        $("#SiriWave").attr("hidden",false);
        eel.takecommand()();
        
    });
  siriWave.start();
});
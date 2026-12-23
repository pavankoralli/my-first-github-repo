# Python ASCII Art Generator

A beginner-friendly Python project that turns any image into ASCII art — a picture drawn only with characters like `@`, `#`, `*`, `+` and `=`.

Built while learning Python, inspired by creative-coding projects on Instagram.

## Sample output

Mountains and sun, generated from a sample picture:

```text
                                                                                
                                                                                
                                                               ....             
                                                            :=**###*=:          
                                                          .=#%%%##%%%#+.        
                                                         .+%##########%*.       
                                                         .#############%:       
                                                         .+%##########%*.       
                                                          .+#%%####%%%*:        
                                                            :+*####*+-.         
                                                              ......            
                          .                                                     
                         ..                                                     
                        .:.  .:.                                                
                      :=+*+::+*+=:                      .--.                    
                    .-******+*****=.                  .:-==-.                   
                   :+**************+:               .:-==--=-:.                 
                 .-******************=.            .-==-----==-.                
                :+********************+:         .:-=---------=-:               
              .-+***********************=.     .:-=------------==:.             
             .=**************************+:  .:-==---------------=-.            
           .-+*****************************-.-==------------------=-:.          
          .=******************************+===---------------------==-.         
        .-+*****************************++=--------------------------=-.        
       .=******************************+=-----------------------------=-:.      
      :+*****************************+=--------------------------------==-.     
    .=*****************************+=------------------------------------=-:    
   :+****************************++=--------------------------------------==:.  
 .=*****************************+=------------------------------------------=-. 
:+****************************+=---------------------------------------------=-:
```

## How it works

1. The image is opened with Pillow and converted to grayscale.
2. It is resized smaller, because ASCII art uses one character per pixel.
3. Each pixel's brightness is matched to a character: dark pixels become dense characters like `@`, bright pixels become light characters like `.`.

## Run it

Install the one dependency:

```bash
pip install -r requirements.txt
```

Open the small window (choose an image, then copy the result):

```bash
python ascii_art_generator.py
```

Or use the terminal:

```bash
python ascii_art_generator.py photo.jpg --width 100 --out art.txt
```

## Tech used

- Python
- Tkinter (window and buttons)
- Pillow / PIL (image processing)

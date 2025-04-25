
# import gradio as gr

# def greet(name, intensity):
#     return "Hello, " + name + "!" * int(intensity)

# demo = gr.Interface(
#     fn=greet,
#     inputs=["text", "slider"],
#     outputs=["text"],
# )

# demo.launch()


## Interface


# import gradio as gr

# def image_classifier(inp):
#     return {'cat': 0.3, 'dog': 0.7}

# demo = gr.Interface(fn=image_classifier, inputs="image", outputs="label")
# demo.launch()


import gradio as gr
# def reverse(text):
#     return text[::-1]
# demo=gr.Interface(reverse,"text","text")
# demo.launch(share=True,auth=("user_name","password"))
# import gradio as gr
# from transformers import pipeline
# pipe=pipeline("image-classification")
# gr.Interface.from_pipeline(pipe).launch()
# def image_generator(prompt):

#     from PIL import Image, ImageDraw
#     img = Image.new('RGB', (200, 200), color='white')
#     draw = ImageDraw.Draw(img)
#     draw.text((10, 90), prompt, fill='black')
#     return img

# demo = gr.Interface(image_generator, gr.Textbox(), gr.Image())
# demo.queue(max_size=20)
# demo.launch()


# import gradio as gr

# def echo(message, history):
#     return message

# # demo = gr.ChatInterface(fn=echo, type="messages", examples=["hello", "hola", "merhaba"], title="Echo Bot")
# # demo.launch()


# import gradio as gr

# def yes(message, history):
#     return "yes"

# def vote(data: gr.LikeData):
#     if data.liked:
#         print("You upvoted this response: " + data.value["value"])
#     else:
#         print("You downvoted this response: " + data.value["value"])

# with gr.Blocks() as demo:
#     chatbot = gr.Chatbot(placeholder="<strong>Your Personal Yes-Man</strong><br>Ask Me Anything")
#     chatbot.like(vote, None, None)
#     gr.ChatInterface(fn=yes, type="messages", chatbot=chatbot)
    
# demo.launch(share=True)


# import gradio as gr
# hello_world=gr.Interface(lambda name:"Hello"+" "+name,"text","text")
# chat=gr.ChatInterface(lambda *args:"Hello"+" "+args[0])
# demo=gr.TabbedInterface([hello_world,chat],["Hello World","Chat Message"])
# demo.launch()

# import gradio as gr
# def welcome(name):
#     return f"Welcome to Gradio {name}"
# with gr.Blocks() as demo:
#     gr.Markdown("HELLO WORLD")
#     inp=gr.Textbox(placeholder="What is your name:")
#     out=gr.Textbox()
#     inp.change(welcome,inp,out)
# demo.launch()


# import gradio as gr

# def welcome(name):
#     return f"Welcome to Gradio, {name}!"

# with gr.Blocks() as demo:
#     gr.Markdown(
#     """
#     # Hello World!
#     Start typing below to see the output.
#     """)
#     inp = gr.Textbox(placeholder="What is your name?")
#     out = gr.Textbox()
#     inp.change(welcome, inp, out)

# if __name__ == "__main__":
#     demo.launch()

# import gradio as gr
# def reverse(text):
#     return text[::-1]
# with gr.Blocks() as demo:
#     button = gr.Button(value="Reverse")
#     button.click(reverse, gr.Textbox(), gr.Textbox())
# demo.launch(share=True, auth=("username", "password"))


# import gradio as gr
# with gr.Blocks() as demo:
#     gr.Markdown("# When you close the tab, hello will be printed to the console")
#     demo.unload(lambda: print("hello"))
# demo.launch()


import gradio as gr

with gr.Blocks() as demo:
    input_text = gr.Textbox()

    @gr.render(inputs=input_text)
    def show_split(text):
        if len(text) == 0:
            gr.Markdown("## No Input Provided")
        else:
            for letter in text:
                with gr.Row():
                    text = gr.Textbox(letter)
                    btn = gr.Button("Clear")
                    btn.click(lambda: gr.Textbox(value=""), None, text)
demo.launch()
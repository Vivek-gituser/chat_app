users=set()

async def application(scope,receive,send):
	#check the requeset type
	if scope["type"]=="websocket":
		# then start linteninig
		data=await receive()

		# check the connection request
		if data["type"]=="websocket.connect":

			#send response
			users.add(send)
			await send({
				"type":"websocket.accept"
				})

	#handsake complete now start listening connecion

	while True:
		msg= await receive()
		if msg["type"]=="websocket.disconnect":
			break

		if msg["type"]=="websocket.receive":
			message=msg.get("text")
			for x in users:
				await x({
					"type":"websocket.send",
					"text":message
					})


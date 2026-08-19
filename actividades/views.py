from datetime import datetime, timezone

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from firebase_admin import db


class ActividadesView(APIView):

    def get(self, request):
        ref = db.reference("actividades")
        datos = ref.get()

        if not datos:
            return Response(
                [],
                status=status.HTTP_200_OK
            )

        actividades = []

        for key, actividad in datos.items():
            actividad["id"] = key
            actividades.append(actividad)

        return Response(
            actividades,
            status=status.HTTP_200_OK
        )

    def post(self, request):
        titulo = request.data.get("titulo")
        descripcion = request.data.get("descripcion")
        responsable = request.data.get("responsable")

        if not titulo or not descripcion or not responsable:
            return Response(
                {
                    "error": "Los campos titulo, descripcion y responsable son obligatorios"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        actividad = {
            "titulo": titulo,
            "descripcion": descripcion,
            "responsable": responsable,
            "fecha_creacion": datetime.now(timezone.utc).isoformat()
        }

        ref = db.reference("actividades")
        resultado = ref.push(actividad)

        actividad["id"] = resultado.key

        return Response(
            actividad,
            status=status.HTTP_201_CREATED
        )

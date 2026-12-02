{
  lib,
  buildPythonPackage,
  hatch,
  pydantic,
  loguru,
}:
buildPythonPackage {
  pname = "qhistory";
  version = "1.0.0";
  pyproject = true;

  src = ./.;

  build-system = [
    hatch
  ];

  dependencies = [
    pydantic
    loguru
  ];

  pythonImportsCheck = [ "qhistory" ];

  meta = {
    homepage = "https://github.com/theobori/qhistory";
    license = lib.licenses.mit;
  };
}

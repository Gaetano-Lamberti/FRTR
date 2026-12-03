% Example 4.7 - differential method, one and two concentrations
% (a) DTBP data of Example 4.2
t = [0 5 10 15 20 30 40 60]';
p = [8.00 9.59 11.03 12.32 13.49 15.48 17.09 19.46]'*1e3;
CA = (3*p(1) - p)/(2*8.314*428);
r = -cdiff(t, CA);  r = r(1:6);  C = CA(2:7);   % 5 ... 40 min
[b, hw] = linfit([ones(6,1) log(C)], log(r));
fprintf('(a) n = %.3f +- %.3f, k = %.4f\n', b(2), hw(2), exp(b(1)))
% (b) R1 of Example 4.1, r1 = k1 CA^alpha CB^beta
t  = [0 .5 1 1.5 2 3 4 6 8 10]';
CA = [1 .806 .663 .571 .493 .381 .287 .173 .107 .065]';
CB = [1 .811 .711 .640 .598 .552 .530 .498 .480 .477]';
r1 = -cdiff(t, CA);  A = CA(2:end-1);  B = CB(2:end-1);
[b, hw] = linfit([ones(8,1) log(A) log(B)], log(r1));
fprintf('(b) alpha = %.2f+-%.2f, beta = %.2f+-%.2f, k1 = %.2f\n', ...
        b(2), hw(2), b(3), hw(3), exp(b(1)))
fprintf('    alpha = beta = 1: k1 = %.2f\n', exp(mean(log(r1./(A.*B)))))

function d = cdiff(t, y)          % centered differences, Eq. (4.8)
dm = t(2:end-1) - t(1:end-2);  dp = t(3:end) - t(2:end-1);
d = (dp.*(y(2:end-1) - y(1:end-2))./dm ...
     + dm.*(y(3:end) - y(2:end-1))./dp)./(dm + dp);
end
function [b, hw] = linfit(X, y)   % least squares, 95% half-widths
b = X\y;  [N, p] = size(X);
s2 = sum((y - X*b).^2)/(N - p);
hw = tinv(0.975, N - p)*sqrt(diag(s2*inv(X'*X)));  % Statistics TB
end
